from pathlib import Path
import json
class Registry:
 def __init__(self,path,default=None):self.p=Path(path);self.p.parent.mkdir(parents=True,exist_ok=True);self.data=json.loads(self.p.read_text()) if self.p.exists() else (default or {'items':{}});self.save()
 def save(self):self.p.write_text(json.dumps(self.data,indent=2,ensure_ascii=False))
 def put(self,key,value):self.data.setdefault('items',{})[key]=value;self.save();return value
 def get(self,key=None):return self.data if key is None else self.data.get('items',{}).get(key)
