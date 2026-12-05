from ali.runtime import ALI
import json
def run():
 a=ALI();print(json.dumps(a.status(),indent=2))
 while True:
  try:s=input('ali> ').strip()
  except EOFError:break
  if s in ('exit','quit'):break
  try:
   if s=='status':print(json.dumps(a.status(),indent=2));continue
   if s=='actor':print(json.dumps(a.actor(),indent=2));continue
   if s=='activate':print(json.dumps(a.activate_payload(),indent=2));continue
   if s=='body':print(json.dumps(a.observe_body(),indent=2));continue
   if s.startswith('specialist '):print(json.dumps(a.create_specialist(s[11:]),indent=2));continue
   if s.startswith('invoke '):
    p=[x.strip() for x in s[7:].split('|')];print(json.dumps(a.invoke_specialist(p[0],{'input':p[1] if len(p)>1 else ''}),indent=2));continue
   if s.startswith('manifest '):
    p=[x.strip() for x in s[9:].split('|')];print(json.dumps(a.create_manifestation(p[0],p[1] if len(p)>1 else 'text',p[2] if len(p)>2 else ''),indent=2));continue
   print('status | actor | activate | body | specialist <purpose> | invoke <id> | <input> | manifest <purpose> | <modality> | <content> | exit')
  except Exception as e:print(type(e).__name__+': '+str(e))
