from src.gate3_2_audit import audit

def test_gate3_2_history_and_intro():
 a=audit();assert a['introduction_unchanged'] and a['historical_manifest_changes']==0 and a['scientific_assets_changed']==0

def test_gate3_2_eight_paragraphs_and_citation_closure():
 a=audit()
 for d in a['text'].values():
  assert d['discussion_paragraphs']==8 and d['discussion_independent_references']>=10
  assert d['cited_reference_count']==a['reference_count']

def test_gate3_2_live_api_facts():
 a=audit();assert len(a['new_references'])==4 and all(r['verified']for r in a['new_references'])

def test_gate3_2_punctuation_and_numbers():
 a=audit();assert a['numeric_checks']>40
 for d in a['text'].values():assert not any(d['format_defects'].values())
