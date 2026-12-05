import hashlib,json,time

def canonical(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def digest_bytes(b): return hashlib.sha256(b).hexdigest()
def digest_obj(x): return digest_bytes(canonical(x).encode())
def now(): return int(time.time())
