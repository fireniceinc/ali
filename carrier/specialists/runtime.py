from dataclasses import dataclass,field
from pathlib import Path
import json,hashlib,time
@dataclass
class Specialist:
 id:str; purpose:str; domain:str; inputs:list; outputs:list; authority:dict; relations:list=field(default_factory=list); state:dict=field(default_factory=dict); active:bool=True
 def check(self,requested):
  scope=self.authority.get('scope') if isinstance(self.authority,dict) else None
  if not isinstance(scope,list): raise PermissionError('specialist authority malformed')
  if not set(requested)<=set(scope): raise PermissionError('specialist authority denied')
 def handle(self,event,requested=None):
  self.check(requested or [])
  if not self.active:return {'status':'inactive'}
  self.state['last_event']=event; self.state['event_count']=self.state.get('event_count',0)+1
  return {'specialist':self.id,'purpose':self.purpose,'accepted':True,'event':event,'state':self.state}
 def wire(self):return self.__dict__
 @classmethod
 def from_wire(cls,d):return cls(**{k:v for k,v in d.items() if k in cls.__dataclass_fields__})
def generate(root,purpose,domain='general',inputs=None,outputs=None,authority=None):
 sid=hashlib.sha256(f'{purpose}:{domain}:{time.time_ns()}'.encode()).hexdigest()[:16]; a=authority if authority is not None else {'scope':[]}; s=Specialist(sid,purpose,domain,inputs or ['relation'],outputs or ['relation'],a)
 p=Path(root)/'generated'/f'specialist-{sid}.json'; p.write_text(json.dumps(s.wire(),indent=2)); return s,p
def load_all(root):
 out={}
 for p in (Path(root)/'generated').glob('specialist-*.json'):
  try:s=Specialist.from_wire(json.loads(p.read_text()));out[s.id]=s
  except Exception:pass
 return out
def persist(root,s): (Path(root)/'generated'/f'specialist-{s.id}.json').write_text(json.dumps(s.wire(),indent=2))
