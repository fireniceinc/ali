# PFX CPL projection resource. This is NOT CPL16/R.
OPS={'DEFINE','EXPECT','GUARD','STEP','CHECK','YIELD','MODE','BIND','SCHEDULE','LIMIT','TRACE','MAP'}
def workflow(*ops):
 out=[]
 for op,args in ops:
  if op not in OPS: raise ValueError('undeclared PFX CPL operation: '+op)
  if not isinstance(args,dict): raise ValueError('PFX CPL arguments must be structured')
  out.append({'op':op,'args':args})
 return out
