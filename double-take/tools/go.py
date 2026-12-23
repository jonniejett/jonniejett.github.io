import sys
from kit import *
import importlib
name,var,out,W,SPP=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
for m in('sets1','sets2'):
    try: M=importlib.import_module(m)
    except ModuleNotFoundError: continue
    if hasattr(M,name): run(getattr(M,name),var,out,W,SPP,getattr(M,'EX',{}).get(name,.2)); break
else: sys.exit('no such scene')
