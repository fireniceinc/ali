from pathlib import Path
import os,platform,subprocess,shutil,json
def _cmd(args):
 try:return subprocess.check_output(args,text=True,stderr=subprocess.DEVNULL,timeout=5).strip()
 except:return None
def discover(root):
 out={'kernel':platform.release(),'machine':platform.machine(),'system':platform.system(),'cpu_count':os.cpu_count(),'termux':bool(os.environ.get('PREFIX')),'free_bytes':shutil.disk_usage(root).free,'android':{},'proc':{},'sys':[],'available_commands':{}}
 for key in ['ro.product.model','ro.product.device','ro.product.board','ro.hardware','ro.build.version.release','ro.build.version.sdk']:
  v=_cmd(['getprop',key]);
  if v:out['android'][key]=v
 for f in ['/proc/cpuinfo','/proc/meminfo','/proc/mounts','/proc/version']:
  p=Path(f)
  if p.exists():out['proc'][f]=p.read_text(errors='ignore')[:8192]
 for p in [Path('/sys/class'),Path('/sys/bus'),Path('/dev')]:
  if p.exists():out['sys'].append({'path':str(p),'entries':sorted(x.name for x in list(p.iterdir())[:256])})
 for c in ['termux-battery-status','termux-camera-info','termux-sensor','termux-telephony-deviceinfo','termux-wifi-connectioninfo','am','cmd','pm','input']:
  out['available_commands'][c]=bool(shutil.which(c))
 return out
