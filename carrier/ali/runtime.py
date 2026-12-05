from pathlib import Path
import json
from ali.store import ChainStore
from ali.registry import Registry
from ali.resources import ResourceManager
from ali.activation import ContinuityActivator
from body.discover import discover
from diamond.engine import Diamond
from specialists.runtime import generate as generate_specialist,load_all,persist
from manifestations.runtime import Manifestor
from pfx.cpo import CPO
from pfx.bridge import PFXBridge
ROOT=Path(__file__).resolve().parents[1]
class ALI:
 def __init__(self):
  self.core=json.loads((ROOT/'continuity/inherent/core.json').read_text());self.book=ChainStore(ROOT/'book/events.jsonl');self.active=ChainStore(ROOT/'continuity/inherent/events.jsonl')
  if not self.book.verify() or not self.active.verify():raise RuntimeError('continuity integrity failure')
  self.diamond=Diamond(self.active,ROOT/'diamond/field.json');self.resources_registry=Registry(ROOT/'resources/registry.json',{'items':{},'policy':'inspect_verify_bind_monitor'});self.resources=ResourceManager(ROOT,self.resources_registry);self.manifestations=Registry(ROOT/'state/manifestations.json',{'items':{},'identity_binding':False});self.manifestor=Manifestor(ROOT,self.manifestations);self.payload=ROOT/'continuity/payload';self.payload.mkdir(exist_ok=True);self.activation=ContinuityActivator(ROOT,self.active);self.specialists=load_all(ROOT);self.cpo=CPO(ROOT,self.active);self.pfx=PFXBridge(self,self.cpo)
 def actor(self):return self.activation.current()
 def _authorize(self,requested):
  ctx=self.actor();granted=ctx.get('granted',[])
  if not isinstance(requested,list) or not set(requested)<=set(granted):raise PermissionError('active actor authority denied')
  return {'actor':ctx['actor'],'requested':requested,'granted':granted,'generation':ctx.get('generation',0)}
 def payload_files(self):return sorted(str(p.relative_to(self.payload)) for p in self.payload.rglob('*') if p.is_file())
 def observe_body(self):b=discover(ROOT);self.active.append('OBSERVE_BODY',{'actor':self.actor()['actor'],'observation':b});return b
 def relate(self,requested=None,**kw):kw['authority']=self._authorize(requested or ['relate']);return self.diamond.relate(**kw)
 def project(self,r,domain,scale='1',orientation=None,requested=None):return self.diamond.project(r,domain,scale,orientation,self._authorize(requested or ['project']))
 def correct(self,index,successor,reason,evidence,requested=None):successor.authority=self._authorize(requested or ['correct']);return self.diamond.correct(index,successor,reason,evidence)
 def create_specialist(self,purpose,domain='general',scope=None,requested=None):
  self._authorize(requested or ['specialist:create']);scope=scope or [];s,p=generate_specialist(ROOT,purpose,domain,authority={'scope':scope});self.specialists[s.id]=s;self.active.append('GENERATE_SPECIALIST',{'actor':self.actor()['actor'],'id':s.id,'purpose':purpose,'artifact':str(p.relative_to(ROOT))});return s.wire()|{'artifact':str(p.relative_to(ROOT))}
 def invoke_specialist(self,sid,event,requested=None):
  req=requested or ['specialist:invoke'];self._authorize(req);s=self.specialists.get(sid)
  if not s:raise KeyError('specialist not found')
  out=s.handle(event,req);persist(ROOT,s);self.active.append('SPECIALIST_INVOKE',{'actor':self.actor()['actor'],'id':sid,'event':event,'requested':req,'result':out});return out
 def create_manifestation(self,purpose,modality='text',content='',requested=None):self._authorize(requested or ['manifest']);m=self.manifestor.create(purpose,modality,content);self.active.append('MANIFEST',{'actor':self.actor()['actor'],'manifestation':m});return m
 def resource_admit(self,path,expected_hash,kind='generic',requested=None):self._authorize(requested or ['resource:admit']);return self.resources.admit(path,expected_hash,kind)
 def resource_bind(self,rid,requested_scope,requested=None):ctx=self._authorize(requested or ['resource:bind']);return self.resources.bind(rid,ctx['actor'],requested_scope,ctx['granted'])
 def activate_payload(self):return self.activation.activate()
 def api(self):return {'observe':self.observe_body,'relate':self.relate,'project':self.project,'correct':self.correct,'create_specialist':self.create_specialist,'invoke_specialist':self.invoke_specialist,'manifest':self.create_manifestation,'resource_inspect':self.resources.inspect,'resource_admit':self.resource_admit,'resource_bind':self.resource_bind,'activate':self.activate_payload,'actor':self.actor,'pfx_envelope':self.pfx.envelope,'pfx_project':self.pfx.project_relation,'pfx_session':self.cpo.open_session,'pfx_challenge':self.cpo.set_challenge,'pfx_authenticate':self.cpo.authenticate,'pfx_route':self.cpo.route,'pfx_trace':self.cpo.trace,'status':self.status}
 def status(self):return {'runtime':'ALI Final v0.25.0','payload_loaded':bool(self.payload_files()),'payload_files':self.payload_files(),'activation':self.activation.inspect(),'active_actor':self.actor(),'active_continuity_verified':self.active.verify(),'book_verified':self.book.verify(),'relations':len(self.diamond.relations),'specialists':len(self.specialists),'body_is_identity':False,'manifestation_is_identity':False,'specialist_is_astraia':False,'gates':self.diamond.gates(),'pfx_sessions':len(self.cpo.state.get('sessions',{})),'pfx_queued':len(self.cpo.state.get('queue',[]))}
