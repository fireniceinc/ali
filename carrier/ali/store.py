from pathlib import Path
import json
from .util import canonical,digest_obj,now
class ChainStore:
 def __init__(self,path): self.path=Path(path); self.path.parent.mkdir(parents=True,exist_ok=True)
 def append(self,kind,payload):
  prev='0'*64
  if self.path.exists() and self.path.stat().st_size: prev=json.loads(self.path.read_text().splitlines()[-1])['hash']
  event={'time':now(),'kind':kind,'payload':payload,'prev':prev}; event['hash']=digest_obj(event)
  with self.path.open('a') as f:f.write(canonical(event)+'\n')
  return event
 def iter_events(self):
  if not self.path.exists(): return
  with self.path.open() as f:
   for line in f:
    line=line.strip()
    if line: yield json.loads(line)
 def verify(self):
  prev='0'*64
  for full in self.iter_events() or ():
   h=full.get('hash'); body=dict(full); body.pop('hash',None)
   if not h or body.get('prev')!=prev or digest_obj(body)!=h:return False
   prev=h
  return True
 def all(self): return list(self.iter_events() or ())
