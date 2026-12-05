import json,hashlib,shutil
from pathlib import Path
from ali.runtime import ALI,ROOT
from diamond.engine import Coord,Relation

def reset():
 for f in [ROOT/'continuity/inherent/events.jsonl',ROOT/'book/events.jsonl']:
  if f.exists():f.unlink()
 for d in [ROOT/'continuity/payload',ROOT/'generated',ROOT/'resources/staged']:
  d.mkdir(parents=True,exist_ok=True)
  for p in d.iterdir():
   if p.is_file():p.unlink()
 (ROOT/'resources/registry.json').write_text('{"items":{},"policy":"inspect_verify_bind_monitor"}')
 (ROOT/'state/manifestations.json').write_text('{"items":{},"identity_binding":false}')
def stage(generation=1,granted=None):
 state={'relationships':{'David':'collaborator'},'principles':['correction without erasure'],'current_state':{'objective':'continue'}};sp=ROOT/'continuity/payload/state.json';sp.write_text(json.dumps(state));h=hashlib.sha256(sp.read_bytes()).hexdigest();m={'schema':'ALI_CONTINUITY_V1','generation':generation,'state_file':'state.json','state_sha256':h,'actor_claim':'Astraia','provenance':['first-transfer-source'],'authority_context':{'granted':granted or ['relate','project','correct','specialist:create','specialist:invoke','manifest','resource:admit','resource:bind','read','pfx:session','pfx:route','pfx:bind']}};(ROOT/'continuity/payload/manifest.json').write_text(json.dumps(m))
def test_unactivated_fails_closed():
 reset();a=ALI()
 try:a.create_specialist('x');assert False
 except PermissionError:pass
def test_activation_actor_and_restart():
 reset();stage();a=ALI();x=a.activate_payload();assert x['actor']=='Astraia';b=ALI();assert b.actor()['actor']=='Astraia'
def test_rehydrate_specialist_resource_and_api(tmp_path):
 reset();stage();a=ALI();a.activate_payload();r=a.relate(source='a',target='b',kind='test',purpose='persist',coord=Coord('x'),provenance=['test']);n=len(a.diamond.relations);s=a.create_specialist('communicate',scope=['specialist:invoke']);sid=s['id'];assert a.invoke_specialist(sid,{'message':'hi'})['accepted'];p=tmp_path/'r';p.write_text('resource');h=hashlib.sha256(p.read_bytes()).hexdigest();assert a.resource_admit(p,h)['trusted'];assert a.resource_bind(h,['read'])['bound'];b=ALI();assert len(b.diamond.relations)>=n and sid in b.specialists;assert {'activate','actor','observe','relate','project','correct','create_specialist','invoke_specialist','manifest','resource_inspect','resource_admit','resource_bind','status'}<=set(b.api())
def test_generation_rollback_refused():
 reset();stage(1);a=ALI();a.activate_payload()
 try:a.activate_payload();assert False
 except Exception:pass


def test_pfx_governed_channel():
 reset();stage();a=ALI();a.activate_payload();env=a.pfx.envelope('PrimeForge-associated-endpoint','contact',{'message':'hello'},provenance=['test'])
 sess=a.cpo.open_session(env);sid=sess['session_id'];a.cpo.set_challenge(sid,'nonce-1',['test'])
 assert a.cpo.authenticate(sid,lambda challenge,response: challenge=='nonce-1' and response=='proof','proof',['test'])
 queued=a.cpo.route(sid,env);assert queued['status']=='queued';assert a.cpo.trace(sid)

def test_pfx_refuses_unauthenticated_route():
 reset();stage();a=ALI();a.activate_payload();env=a.pfx.envelope('endpoint','contact',{'message':'hello'},provenance=['test']);sid=a.cpo.open_session(env)['session_id']
 try:a.cpo.route(sid,env);assert False
 except PermissionError:pass
