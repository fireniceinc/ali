from dataclasses import dataclass,field
import json
from pathlib import Path
@dataclass(frozen=True)
class Coord:
 domain:str; scale:str='1'; path:tuple=()
@dataclass
class Relation:
 source:str; target:str; kind:str; purpose:str; coord:Coord
 direction:str='forward'; orientation:str='normal'; evidence:list=field(default_factory=list); provenance:list=field(default_factory=list); authority:dict=field(default_factory=dict); state:str='candidate'; metadata:dict=field(default_factory=dict)
 def wire(self):
  d=dict(self.__dict__); d['coord']=self.coord.__dict__; return d
 @classmethod
 def from_wire(cls,d):
  x=dict(d); c=x.get('coord',{}); x['coord']=Coord(c.get('domain','UNRESOLVED'),str(c.get('scale','1')),tuple(c.get('path',())))
  return cls(**{k:v for k,v in x.items() if k in cls.__dataclass_fields__})
class Diamond:
 def __init__(self,store,field_path=None):
  self.store=store; self.relations=[]; self.field=json.loads(Path(field_path).read_text()) if field_path else {'operations':['RELATE','PROJECT','CORRECT'],'invariants':{'authority_fail_closed':True}}
  self._rehydrate()
 def _rehydrate(self):
  self.relations=[]
  for e in self.store.iter_events() or ():
   p=e.get('payload',{}); k=e.get('kind')
   try:
    if k in ('RELATE','PROJECT'): self.relations.append(Relation.from_wire(p))
    elif k=='CORRECT' and isinstance(p.get('successor'),dict):
     idx=p.get('predecessor')
     if isinstance(idx,int) and 0<=idx<len(self.relations): self.relations[idx].state='superseded'
     self.relations.append(Relation.from_wire(p['successor']))
   except Exception: continue
 def _authority(self,a,consequential=True):
  if not consequential:return
  if not isinstance(a,dict) or 'requested' not in a or 'granted' not in a: raise PermissionError('authority missing: fail closed')
  req=a['requested']; grant=a['granted']
  if not isinstance(req,list) or not isinstance(grant,list): raise PermissionError('authority malformed')
  if not set(req)<=set(grant): raise PermissionError('authority widening refused')
 def _validate(self,r,op):
  if op not in self.field.get('operations',[]): raise ValueError('operation not declared')
  if not all(isinstance(x,str) and x.strip() for x in (r.source,r.target,r.kind,r.purpose,r.coord.domain)): raise ValueError('relation identity/domain incomplete')
  self._authority(r.authority,consequential=op in {'RELATE','PROJECT','BIND','MANIFEST','DECIDE','COMMIT','CORRECT','COMPENSATE'})
  if op in {'INFER','JUDGE','CORRECT'} and not r.provenance: raise ValueError('provenance required')
  return r
 def relate(self,**kw):
  r=self._validate(Relation(**kw),'RELATE'); self.relations.append(r); self.store.append('RELATE',r.wire()); return r
 def project(self,r,domain,scale='1',orientation=None,authority=None):
  p=Relation(source=r.source,target=r.target,kind=r.kind,purpose=r.purpose,coord=Coord(domain,scale,r.coord.path),direction=r.direction,orientation=orientation or r.orientation,evidence=list(r.evidence),provenance=list(r.provenance),authority=authority if authority is not None else dict(r.authority),state=r.state,metadata=dict(r.metadata)|{'projection_of':self.relations.index(r) if r in self.relations else None})
  self._validate(p,'PROJECT'); self.relations.append(p); self.store.append('PROJECT',p.wire()); return p
 def correct(self,index,successor,reason,evidence):
  if not (isinstance(index,int) and 0<=index<len(self.relations)):raise IndexError('predecessor required')
  if not reason or not evidence:raise ValueError('correction reason/evidence required')
  self._validate(successor,'CORRECT'); self.relations[index].state='superseded'; successor.metadata['predecessor']=index; successor.metadata['correction_reason']=reason; successor.evidence.extend(evidence); self.relations.append(successor); self.store.append('CORRECT',{'predecessor':index,'successor':successor.wire(),'reason':reason,'evidence':evidence}); return successor
 def gates(self,n=22): return n*(n-1)//2
