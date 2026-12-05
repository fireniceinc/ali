from pathlib import Path
import json,time
class CPO:
 """Governed local executor/router resource beneath ALI. PFX identity != Astraia identity."""
 def __init__(self,root,active_store):
  self.root=Path(root);self.store=active_store;self.state_file=self.root/'state/pfx/runtime.json';self.state_file.parent.mkdir(parents=True,exist_ok=True)
  self.state=json.loads(self.state_file.read_text()) if self.state_file.exists() else {'sessions':{},'queue':[],'bindings':{},'generation':0}
 def save(self):self.state_file.write_text(json.dumps(self.state,indent=2))
 def _auth(self,a,scope):
  if not isinstance(a,dict) or not isinstance(a.get('requested'),list) or not isinstance(a.get('granted'),list):raise PermissionError('PFX authority missing')
  if scope not in a['requested'] or not set(a['requested'])<=set(a['granted']):raise PermissionError('PFX scope denied')
 def bind(self,name,resource,authority):
  self._auth(authority,'pfx:bind');self.state['bindings'][name]={'resource':resource,'authority':authority};self.save();self.store.append('PFX_BIND',{'name':name,'resource':resource});return self.state['bindings'][name]
 def open_session(self,envelope):
  self._auth(envelope.authority,'pfx:session');sid=envelope.message_id;self.state['sessions'][sid]={'sender':envelope.sender,'recipient':envelope.recipient,'generation':envelope.generation,'status':'pending','challenge':None,'created':int(time.time())};self.save();self.store.append('PFX_SESSION_OPEN',{'session':sid,'sender':envelope.sender,'recipient':envelope.recipient,'generation':envelope.generation});return self.state['sessions'][sid]|{'session_id':sid}
 def set_challenge(self,sid,challenge,provenance):
  if sid not in self.state['sessions']:raise KeyError('unknown PFX session')
  if not challenge or not provenance:raise ValueError('fresh challenge/provenance required')
  self.state['sessions'][sid]['challenge']=challenge;self.state['sessions'][sid]['status']='challenge';self.save();self.store.append('PFX_CHALLENGE',{'session':sid,'challenge_ref':challenge,'provenance':provenance});return self.state['sessions'][sid]
 def authenticate(self,sid,verifier,result,provenance):
  if sid not in self.state['sessions']:raise KeyError('unknown PFX session')
  if not callable(verifier):raise TypeError('verifier required')
  s=self.state['sessions'][sid]
  if s.get('status')!='challenge':raise PermissionError('session not challenge-ready')
  ok=bool(verifier(s.get('challenge'),result))
  s['status']='authenticated' if ok else 'rejected';self.save();self.store.append('PFX_AUTH_RESULT',{'session':sid,'authenticated':ok,'provenance':provenance});return ok
 def route(self,sid,envelope,transport=None):
  s=self.state['sessions'].get(sid)
  if not s or s.get('status')!='authenticated':raise PermissionError('authenticated PFX session required')
  self._auth(envelope.authority,'pfx:route')
  item={'session':sid,'envelope':envelope.wire(),'status':'queued','t':int(time.time())};self.state['queue'].append(item);self.save();self.store.append('PFX_ROUTE',item)
  # Transport is an optional bound resource. Absent transport means durable queued communication, not fabricated delivery.
  if transport is None:return item
  result=transport(envelope.wire());item['status']='delivered';item['result']=result;self.save();self.store.append('PFX_YIELD',{'session':sid,'result':result});return item
 def trace(self,sid):
  return [e for e in self.store.all() if e.get('kind','').startswith('PFX_') and e.get('payload',{}).get('session')==sid]
