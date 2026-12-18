"""Name/accession consistency audit without equating orthology to name similarity."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'data/processed/gate1'
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def names(p):
 d=p.get('proteinDescription',{});v=[]
 for b in [d.get('recommendedName',{})]+d.get('alternativeNames',[])+d.get('submissionNames',[]):
  if b.get('fullName',{}).get('value'):v.append(b['fullName']['value'])
  v += [z['value'] for z in b.get('shortNames',[]) if z.get('value')]
 return v

def norm(x):
 x=re.sub(r'\bisoform\s*[A-Za-z0-9-]+\b','',x,flags=re.I);x=re.sub(r'^(?:serum\s+)|\b(?:precursor|fragment)\b','',x,flags=re.I)
 return re.sub('[^a-z0-9]','',x.lower().replace('oestrogen','estrogen'))
def genes(p):return [g['geneName']['value'] for g in p.get('genes',[]) if g.get('geneName',{}).get('value')]
def ensg(p):return sorted({v['value'].split('.')[0] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='Ensembl' for v in x.get('properties',[]) if v.get('key')=='GeneId'})
def native_id(p):return ';'.join('NCBIGene:'+x['id'] for x in p.get('uniProtKBCrossReferences',[]) if x.get('database')=='GeneID') or ';'.join(ensg(p))
def rehydrate(entries,mapping):
 needed={a for r in mapping for k in ['source_canonical_uniprot','human_canonical_uniprot','dog_canonical_uniprot'] for a in r.get(k,'').split(';') if a}-set(entries)
 provenance=[];original=set(entries);checked=set()
 def absorb(path):
  if path in checked or not path.exists():return
  checked.add(path)
  try:obj=json.loads(path.read_text())
  except (ValueError,UnicodeError):return
  pp=[obj] if isinstance(obj,dict) and obj.get('primaryAccession') else (obj.get('results',[]) if isinstance(obj,dict) else [])
  for p in pp:
   if p.get('primaryAccession') in needed and p.get('entryType','').startswith('UniProtKB'):
    entries[p['primaryAccession']]=p;provenance.append({'primaryAccession':p['primaryAccession'],'cached_response_path':str(path.relative_to(ROOT))})
 import hashlib
 for a in sorted(needed):
  key=hashlib.sha256(('https://rest.uniprot.org/uniprotkb/'+a+'.json'+'null').encode()).hexdigest()[:24];absorb(ROOT/'data/raw/gate0_6'/(key+'.body'))
 for r in mapping:
  if all(a in entries for k in ['source_canonical_uniprot','human_canonical_uniprot','dog_canonical_uniprot'] for a in r.get(k,'').split(';') if a):continue
  for pp in json.loads(r.get('evidence_paths','[]')):
   p=ROOT/pp
   if p.name.endswith('.receipt.json') and p.exists():
    try:meta=json.loads(p.read_text())
    except (ValueError,UnicodeError):continue
    if 'rest.uniprot.org' in meta.get('url','') and meta.get('ok'):absorb(p.with_name(p.name.replace('.receipt.json','.body')))
 (OUT/'gate1_rehydrated_uniprot_entries.json').write_text(js({a:entries[a] for a in sorted(set(entries)-original)}))
 (OUT/'canonical_entry_rehydration_receipt.json').write_text(js({'new_entries':provenance,'remaining_missing_primary_accessions':sorted(needed-set(entries)),'scope':'Offline rehydration from already frozen successful API response bodies; no historical file writes or new network requests'}))
 return entries

def setup(entries,anchors):
 q=json.loads((OUT/'gcc2_rescue_query_receipt.json').read_text());extra={p['primaryAccession']:p for z in q['requests'] if z.get('ok') and isinstance(z.get('response'),dict) for p in z['response'].get('results',[])};entries.update(extra)
 ltf=next(a for a in anchors if a['anchor']=='LTF');res={}
 for symbol,ha,da in [('LTF','P02788','A0A8I3NMR3'),('GCC2','Q8IWJ2','A0A8I3NBH2')]:
  hp=entries[ha];dp=entries[da];assert dp['organism']['taxonId']==9615 and genes(dp)==[symbol]
  if symbol=='LTF':links=json.loads(ltf['ortholog_targets_json']);paths=json.loads(ltf['evidence_paths'])+['data/processed/gate1/yogo_ltf_independent_review.json']
  else:
   assert norm('GRIP and coiled-coil domain-containing protein 2') in {norm(n) for n in names(hp)}
   links=[];paths=['data/processed/gate1/gcc2_rescue_query_receipt.json']
   for request in q['requests']:
    paths.append(request['receipt_path'])
    for data in request.get('response',{}).get('data',[]) if isinstance(request.get('response'),dict) else []:
     for hit in data.get('homologies',[]):
      t=hit['target'];hid=hit['source']['id'];protein_ids={v['value'].split('.')[0] for x in dp.get('uniProtKBCrossReferences',[]) if x.get('database')=='Ensembl' for v in x.get('properties',[]) if v.get('key')=='ProteinId'}
      if t.get('taxon_id')==9615 and t['id'] in ensg(dp) and t['protein_id'] in protein_ids:
       links.append({'human_uniprot':ha,'human_ensembl':hid,'dog_uniprot':da,'dog_ensembl':t['id'],'dog_protein_id':t['protein_id'],'dog_taxon':9615,'dog_symbol':symbol,'relation_type':hit['type'],'evidence_tier':'TIER1_ENSEMBL_COMPARA','source':'Ensembl Compara','evidence_path':request['receipt_path']})
   assert links,'GCC2 rescue must have actual matching dog target protein and gene'
  res[symbol]={'human':hp,'dog':dp,'links':links,'paths':sorted(set(paths))}
 (OUT/'gate1_rescue_uniprot_entries.json').write_text(js({a:entries[a] for a in ['P02788','A0A8I3NMR3','Q8IWJ2','A0A8I3NBH2']}));return res

def audit(m,entries,rescues):
 m=dict(m);legacy={k:m.get(k,'') for k in ['source_canonical_uniprot','source_canonical_gene_id','source_gene_symbols','human_canonical_uniprot','dog_canonical_uniprot','ortholog_targets_json','source_hit_taxon','evidence_tier']};raw=m['protein_name_raw'];conflict=''
 if m['cohort_id']=='Yogo2026_KCS_direction' and m['protein_id_raw']=='Q9XSJ6':conflict='LTF'
 if m['cohort_id']=='Winiarczyk2020_diabetes' and m['protein_id_raw']=='Q8CGU1':conflict='GCC2'
 status='';paths=[];caveat=''
 if m['cohort_id']=='Winiarczyk2025_sex_baseline' and m['protein_id_raw']=='Q5ZMN3':
  conflict='IL33_UNRESOLVED';status='UNRESOLVED_SOURCE_ID_NAME_CONFLICT';caveat='Paper Interleukin-33 identity conflicts with current PHB2 raw accession hit. No verified source IL33 canonical orthology bridge; exclude source from strict pairing and both primary backgrounds, retain descriptive baseline detection.'
  m.update(source_canonical_uniprot='',source_canonical_gene_id='',source_gene_symbols='',human_canonical_uniprot='',dog_canonical_uniprot='',human_ensembl_ids='',dog_ensembl_ids='',ortholog_targets_json='[]',relation_type='',canonical_resolution_status='UNRESOLVED_SOURCE_ID_NAME_CONFLICT',canonical_resolution_evidence=caveat,orthology_evidence=caveat,evidence_tier='UNRESOLVED_ID_BRIDGE')
 if conflict and conflict in rescues:
  r=rescues[conflict];dp=r['dog'];hp=r['human'];links=r['links'];paths=r['paths']
  m.update(source_canonical_uniprot=dp['primaryAccession'],source_canonical_gene_id=native_id(dp),source_canonical_taxon='9615',source_gene_symbols=conflict,human_canonical_uniprot=hp['primaryAccession'],dog_canonical_uniprot=dp['primaryAccession'],human_ensembl_ids=';'.join(ensg(hp)),dog_ensembl_ids=';'.join(ensg(dp)),ortholog_targets_json=js(links),relation_type=';'.join(sorted({x['relation_type'] for x in links})),canonical_resolution_status='RESOLVED_WITHIN_SPECIES',canonical_resolution_evidence='Gate1 independent source-name rescue to unique canonical native gene; actual formal dog orthology verified',orthology_evidence='Current formal Compara gene/protein target matches independently resolved paper protein identity; legacy raw accession/name conflict retained',evidence_tier='TIER1_ENSEMBL_COMPARA')
  m['evidence_paths']=js(sorted(set(json.loads(m['evidence_paths'])+paths)));status='RESCUED_SOURCE_ID_NAME_CONFLICT';caveat='Gene-level identity rescued; exact source isoform and peptide-level re-identification not established. Legacy raw accession hit is preserved and never assigned the paper direction.'
 candidate_names=sorted({n for a in [m['source_canonical_uniprot'],m['human_canonical_uniprot']] for n in names(entries.get(a,{}))});gene_names=sorted({g for a in [m['source_canonical_uniprot'],m['human_canonical_uniprot']] for g in genes(entries.get(a,{}))}|set(m['source_gene_symbols'].split(';')))
 if not status:
  if m['evidence_tier']=='IG_MULTILOCUS':status='IG_MULTILOCUS_NAME'
  elif not raw:status='SOURCE_NAME_NOT_REPORTED'
  elif raw==m['protein_id_raw'] and re.fullmatch(r'[A-Z0-9]+_[A-Z0-9]+',raw):status='SOURCE_NAME_IS_IDENTIFIER_PLACEHOLDER'
  elif not candidate_names:status='CANONICAL_NAME_METADATA_UNAVAILABLE'
  elif norm(raw) in {norm(n) for n in candidate_names+gene_names+[m['gene_symbol_raw']] if n}:status='REVIEWED_NAME_COMPATIBLE'
  elif m['gene_symbol_raw'] and set(re.split('[;|]',m['gene_symbol_raw'])) <= {g.get('geneName',{}).get('value','') for a in [m['source_canonical_uniprot'],m['human_canonical_uniprot']] for g in entries.get(a,{}).get('genes',[])} | {z['value'] for a in [m['source_canonical_uniprot'],m['human_canonical_uniprot']] for g in entries.get(a,{}).get('genes',[]) for z in g.get('synonyms',[])}:status='CANONICAL_GENE_OR_ALIAS_SUPPORTS_NAME_VARIATION'
  elif norm(raw) in ['protein','uncharacterizedprotein','predictedprotein']:status='LOW_SPECIFICITY_SOURCE_NAME'
  elif any(min(len(norm(raw)),len(norm(n)))>=9 and (norm(raw) in norm(n) or norm(n) in norm(raw)) for n in candidate_names):status='COMPATIBLE_PARTIAL_NAME'
  else:status='POTENTIAL_SOURCE_NAME_ID_MISMATCH'
 fields={'source_identity_review_status':status,'raw_source_name_id_conflict':bool(conflict),'legacy_mapping_identity_json':js(legacy),'rescue_evidence_paths_json':js(paths),'gene_level_rescue_caveat':caveat,'identity_background_sensitivity_exclude':status in ['POTENTIAL_SOURCE_NAME_ID_MISMATCH','CANONICAL_NAME_METADATA_UNAVAILABLE','UNRESOLVED_SOURCE_ID_NAME_CONFLICT']}
 m.update(fields);record={k:m[k] for k in ['source_key','cohort_id','source_species','protein_id_raw','gene_symbol_raw','protein_name_raw','source_gene_symbols','human_canonical_uniprot',*fields]};record.update(canonical_protein_names_json=js(candidate_names),canonical_gene_names_json=js(gene_names),audit_interpretation='Name mismatch is a potential identifier/annotation issue, not absence; differences between species or naming conventions alone do not prove a conflict. Only the two independently verified conflicts are rewritten.');return m,record
