from pathlib import Path
import json,hashlib,time
class Manifestor:
 def __init__(self,root,registry):self.root=Path(root);self.registry=registry
 def create(self,purpose,modality,content,bindings=None):
  mid=hashlib.sha256(f'{purpose}:{modality}:{time.time_ns()}'.encode()).hexdigest()[:16]
  obj={'id':mid,'purpose':purpose,'modality':modality,'content':content,'bindings':bindings or [],'replaceable':True,'identity_binding':False,'active':True}
  p=self.root/'generated'/f'manifestation-{mid}.json';p.write_text(json.dumps(obj,indent=2));obj['artifact']=str(p.relative_to(self.root));self.registry.put(mid,obj);return obj
