import sys,importlib
sys.modules['kit']=importlib.import_module('kit_only')
name=sys.argv[1]
for i in sys.argv[2:]:
    for m in('sets1','sets2'):
        M=importlib.import_module(m)
        if hasattr(M,name): sys.modules['kit'].run(getattr(M,name),i,f'o_{name}_{i}',f'f_{name}0.json',1440,20,getattr(M,'EX',{}).get(name,.2)); break
