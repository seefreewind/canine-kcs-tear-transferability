"""Deterministic evidence receipts for core seed papers. No statistical integration."""
import json,re
import pandas as pd
from lxml import etree
from common import *

def main():
 d=pd.read_csv(OUT/'prisma_audit_ledger.csv').fillna('unknown');a=pd.read_csv(OUT/'asset_inventory.csv');receipts=[]
 records=json.loads((OUT/'literature_records.json').read_text())
 for doi,pmc,pattern in [
 ('10.3390/ani16020160','PMC12837657',r'seven Beagle dogs with KCS and five healthy Beagles'),
 ('10.14202/vetworld.2021.1711-1717','PMC8304416',r'Twenty-eight dogs of any breed were enrolled in the study')]:
  p=next((x for x in records if x.get('doi')==doi),{})
  abstract=p.get('abstractText','');match=re.search(pattern,abstract,re.I)
  ix=d.record_id==doi
  if match:
   d.loc[ix,'sample_size']='KCS=7; healthy=5' if doi.startswith('10.3390') else '28 total; arm allocation requires full-text verification'
   receipts.append({'doi':doi,'field':'sample_size','source':'EuropePMC abstract','verbatim':match.group(0)})
 # The benchmark is a computational sequence study, not a human disease cohort.
 ix=d.record_id=='10.1016/j.jtos.2025.05.004'
 d.loc[ix,'layer']='L1_Baseline';d.loc[ix,'inclusion_status']='EXCLUDE';d.loc[ix,'exclusion_reason']='COMPUTATIONAL_SEQUENCE_BENCHMARK_NO_DISEASE_COHORT'
 # XML evidence text for explicit review, do not infer readiness from keyword matching.
 for pmc in ['PMC12837657','PMC8304416','PMC9768899']:
  p=RAW/'pmc_papers'/(pmc+'.xml')
  if p.exists():
   root=etree.fromstring(p.read_bytes())
   for table in root.findall('.//table-wrap'):
    receipts.append({'pmcid':pmc,'table_id':table.get('id',''),'caption':' '.join(table.find('caption').itertext()) if table.find('caption') is not None else '', 'table_text':' '.join(table.itertext())})
 # Core inline tables reviewed directly from downloaded JATS; limits retained.
 for doi,pmc,tableid in [('10.14202/vetworld.2021.1711-1717','PMC8304416','T1'),('10.1186/s12917-022-03543-7','PMC9768899','Tab1')]:
  xml=RAW/'pmc_papers'/(pmc+'.xml')
  if not xml.exists():continue
  root=etree.fromstring(xml.read_bytes());tables=root.xpath('.//table-wrap[@id="'+tableid+'"]')
  if not tables:continue
  text=' '.join(tables[0].itertext())
  if 'Identified proteins' not in text:continue
  ix=d.record_id==doi
  d.loc[ix,'has_processed_table']=True;d.loc[ix,'inclusion_status']='INCLUDE_READY';d.loc[ix,'exclusion_reason']=''
  d.loc[ix,'evidence_path']='data/raw/pmc_papers/'+pmc+'.xml#'+tableid
  d.loc[ix,'platform']='unknown'
  if pmc=='PMC8304416':
   d.loc[ix,'sample_size']='28 unique dogs: healthy=15; KCS=13; CsA followup=10 of KCS'
   d.loc[ix,'normalization_basis']='relative_abundance'
   d.loc[ix,'notes']='Direction-only 12 spots; pooled groups and triplicate gels, not individual quantitative replicates; 2DE-MS instrument unspecified in methods; source p values are not independent-animal statistics'
  else:
   d.loc[ix,'layer']='L1_Baseline';d.loc[ix,'disease_subtype']='Healthy-Baseline'
   d.loc[ix,'sample_size']='16 healthy dogs; pools of four'
   d.loc[ix,'sampling_method']='Schirmer strip / capillary / sponge'
   d.loc[ix,'normalization_basis']='relative_abundance'
   d.loc[ix,'notes']='Identification-only 14 selected spots; collection-method comparison; 2DE with LC-MS/MS identification; no disease contrast'
  a.loc[a.record_id==doi,'validated_for_gate1']=True
  receipts.append({'doi':doi,'table_id':tableid,'review':'verified identification/direction table; no quantitative effect-size reconstruction'})
 # Human MGD cohort: primary Table 1 contains accession, p value, and MGD/control ratio.
 doi='10.3390/ijms242015115';pmc='PMC10606780';xml=RAW/'pmc_papers'/(pmc+'_ncbi.xml')
 if xml.exists():
  root=etree.parse(str(xml));tables=root.xpath('.//table-wrap[@id="ijms-24-15115-t001"]')
  if tables and 'MGD/Control' in ' '.join(tables[0].itertext()):
   ix=d.record_id==doi
   for col,val in dict(layer='L3_Human_DED',species='Homo sapiens',disease_subtype='EDE/MGD',sample_size='MGD=10; controls=11',sampling_method='Schirmer strip',platform='LC-MS/MS-LFQ',normalization_basis='relative_abundance',has_processed_table=True,inclusion_status='INCLUDE_READY',exclusion_reason='',evidence_path='data/raw/pmc_papers/PMC10606780_ncbi.xml#ijms-24-15115-t001',notes='Published selected differential protein table; ratios are MGD/control, not log2FC; protein-level nominal p values; full unfiltered matrix is Supplementary File S1, separate availability check').items():d.loc[ix,col]=val
   a.loc[a.record_id==doi,'validated_for_gate1']=True
   receipts.append({'doi':doi,'table_id':'ijms-24-15115-t001','sample_source':'Table 3','platform_source':'section 4.3','sampling_source':'section 4.2'})
 # 2026 seed is qualitative identification only: retain as candidate, not disease effect table.
 ix=d.record_id=='10.3390/ani16020160'
 d.loc[ix,'notes']='Table 3 explicitly states qualitative identification only, no quantitative comparison/statistical analysis. Table 2 gives descriptive estimated total protein flux; cannot infer protein-specific flux or fold changes.'
 (OUT/'core_evidence_receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2))
 d.to_csv(OUT/'prisma_audit_ledger.csv',index=False)
 a.to_csv(OUT/'asset_inventory.csv',index=False)
if __name__=='__main__':main()
