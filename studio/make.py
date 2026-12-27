# python make.py <file without .py> <name> [<name> ...]   renders each picture to out/<name>.jpg (684 x 716)
import sys, time, os, importlib, traceback
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.getcwd()]; os.makedirs('out',exist_ok=True)
m=importlib.import_module(sys.argv[1])
for n in sys.argv[2:]:
    t=time.time()
    try: getattr(m,n)().render(os.path.abspath(f'out/{n}.jpg')); print('ok',n,round(time.time()-t),'s')
    except Exception: print('FAIL',n,traceback.format_exc()[-700:])
