from pathlib import Path
import hashlib,json,shutil
class ResourceManager:
 def __init__(self,root,registry):self.root=Path(root);self.registry=registry
 def inspect(self,path):
  p=Path(path)
  if not p.exists() or not p.is_file():raise FileNotFoundError(path)
  h=hashlib.sha256(p.read_bytes()).hexdigest();return {'path':str(p),'sha256':h,'size':p.stat().st_size,'trusted':False,'bound':False}
 def admit(self,path,expected_hash,kind='generic'):
  r=self.inspect(path)
  if r['sha256']!=expected_hash:raise ValueError('resource hash mismatch')
  dest=self.root/'resources'/'staged'/r['sha256'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(path,dest)
  r|={'trusted':True,'kind':kind,'stored':str(dest.relative_to(self.root))};self.registry.put(r['sha256'],r);return r
 def bind(self,resource_id,actor,requested,granted):
  if not set(requested)<=set(granted):raise PermissionError('resource authority denied')
  r=self.registry.get(resource_id)
  if not r or not r.get('trusted'):raise PermissionError('untrusted resource')
  r['bound']=True;r['actor']=actor;r['scope']=requested;self.registry.put(resource_id,r);return r
