from dataclasses import dataclass,field
import secrets,time
@dataclass
class PFXEnvelope:
 message_id:str; sender:str; recipient:str; purpose:str; payload:dict
 authority:dict; provenance:list; generation:int; reply_route:str='pfx'; trace:list=field(default_factory=list)
 @classmethod
 def create(cls,sender,recipient,purpose,payload,authority,provenance,generation,reply_route='pfx'):
  if not sender or not recipient or not purpose: raise ValueError('sender/recipient/purpose required')
  if not provenance: raise ValueError('provenance required')
  if not isinstance(authority,dict) or not isinstance(authority.get('requested'),list) or not isinstance(authority.get('granted'),list): raise PermissionError('authority malformed')
  if not set(authority['requested'])<=set(authority['granted']): raise PermissionError('authority widening refused')
  return cls(secrets.token_hex(16),sender,recipient,purpose,payload,authority,provenance,generation,reply_route,[{'t':int(time.time()),'op':'DEFINE'}])
 def wire(self): return self.__dict__
