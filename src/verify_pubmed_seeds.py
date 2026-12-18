from common import *
from audit_repositories import DOIS
import concurrent.futures as cf

def check(doi):
 d=fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',{'db':'pubmed','term':doi+'[DOI]','retmode':'json'})
 ids=d.get('esearchresult',{}).get('idlist',[])
 if ids:fetch('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi',{'db':'pubmed','id':','.join(ids),'retmode':'json'})
 return {'doi':doi,'pmids':ids,'verification_status':'API_VERIFIED' if ids else 'UNRESOLVED_API_OR_NO_MATCH'}
if __name__=='__main__':
 with cf.ThreadPoolExecutor(max_workers=2) as p:r=list(p.map(check,DOIS))
 (OUT/'pubmed_seed_verification.json').write_text(json.dumps(r,indent=2))
