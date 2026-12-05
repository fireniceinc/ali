from pathlib import Path
import hashlib,json
class ActivationError(RuntimeError):pass
class ContinuityActivator:
 def __init__(self,root,active_store):self.root=Path(root);self.slot=self.root/'continuity/payload';self.active=active_store
 def _hash(self,p):return hashlib.sha256(p.read_bytes()).hexdigest()
 def current(self):
  actor={'actor':'ALI_CARRIER_UNACTIVATED','generation':0,'granted':[],'activation_hash':None}
  for e in self.active.iter_events() or ():
   if e.get('kind')=='ACTIVATE_CONTINUITY':
    p=e.get('payload',{});actor={'actor':p.get('actor_claim','UNRESOLVED'),'generation':p.get('generation',0),'granted':p.get('authority_context',{}).get('granted',[]),'activation_hash':e.get('hash')}
  return actor
 def inspect(self):
  m=self.slot/'manifest.json'
  if not m.exists():return {'ready':False,'reason':'manifest absent'}
  try:doc=json.loads(m.read_text())
  except Exception:return {'ready':False,'reason':'manifest invalid'}
  required={'schema','generation','state_file','state_sha256','actor_claim','provenance','authority_context'}
  if not required<=set(doc):return {'ready':False,'reason':'manifest incomplete'}
  state=self.slot/doc.get('state_file','')
  if not state.exists():return {'ready':False,'reason':'state absent'}
  if self._hash(state)!=doc.get('state_sha256'):return {'ready':False,'reason':'state hash mismatch'}
  if not isinstance(doc.get('provenance'),list) or not doc['provenance']:return {'ready':False,'reason':'provenance absent'}
  ac=doc.get('authority_context')
  if not isinstance(ac,dict) or not isinstance(ac.get('granted'),list):return {'ready':False,'reason':'authority context malformed'}
  if not isinstance(doc.get('generation'),int) or doc['generation']<=self.current()['generation']:return {'ready':False,'reason':'generation not monotonic'}
  return {'ready':True,'manifest':doc,'state':state}
 def activate(self):
  x=self.inspect()
  if not x.get('ready'):raise ActivationError(x.get('reason'))
  state=json.loads(x['state'].read_text());doc=x['manifest']
  if doc['schema']!='ALI_CONTINUITY_V1':raise ActivationError('unsupported continuity schema')
  if not isinstance(state,dict) or not {'relationships','principles','current_state'}<=set(state):raise ActivationError('continuity state incomplete')
  payload={'generation':doc['generation'],'actor_claim':doc['actor_claim'],'state_sha256':doc['state_sha256'],'provenance':doc['provenance'],'authority_context':doc['authority_context'],'relationships':state['relationships'],'principles':state['principles'],'current_state':state['current_state']}
  event=self.active.append('ACTIVATE_CONTINUITY',payload)
  return self.current()|{'state':state,'activation_hash':event['hash']}
