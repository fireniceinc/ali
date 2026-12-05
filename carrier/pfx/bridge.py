from .envelope import PFXEnvelope
from .cpl import workflow
class PFXBridge:
 def __init__(self,ali,cpo):self.ali=ali;self.cpo=cpo
 def envelope(self,recipient,purpose,payload,requested=None,provenance=None):
  ctx=self.ali._authorize(requested or ['pfx:session','pfx:route'])
  return PFXEnvelope.create(ctx['actor'],recipient,purpose,payload,ctx,provenance or ['ALI->PFX projection'],ctx.get('generation',self.ali.actor().get('generation',0)))
 def project_relation(self,relation,recipient,purpose='communicate'):
  e=self.envelope(recipient,purpose,{'relation':relation.wire()},provenance=list(relation.provenance) or ['CPL16/R projection'])
  wf=workflow(('DEFINE',{'message_id':e.message_id}),('GUARD',{'authority':e.authority}),('BIND',{'recipient':recipient}),('TRACE',{'provenance':e.provenance}),('YIELD',{'reply_route':e.reply_route}))
  return {'envelope':e,'workflow':wf}
