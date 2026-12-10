import sys, io, contextlib, importlib.util, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
spec=importlib.util.spec_from_file_location('cells',sys.argv[1]); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
out=sys.argv[2]; prefix=sys.argv[3]
ns={}; results={}
cur={'id':None,'n':0}
def fake_show(*a,**k):
    cur['n']+=1; fn=f"{out}/{prefix}-{cur['id']}-{cur['n']}.svg"
    plt.savefig(fn,bbox_inches='tight'); plt.savefig(fn.replace('.svg','.png'),dpi=80,bbox_inches='tight'); plt.close('all')
    results.setdefault(cur['id'],{}).setdefault('figs',[]).append(fn)
for cid,title,code in m.CELLS:
    cur['id']=cid; cur['n']=0
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code.replace('plt.show()','__show__()'),cid,'exec'),ns|{'__show__':fake_show} if False else ns.setdefault('__show__',fake_show) and ns)
    results.setdefault(cid,{})['out']=buf.getvalue()
json.dump(results,open(f'{out}/{prefix}-results.json','w'),ensure_ascii=False,indent=1)
for cid,_,_ in m.CELLS:
    r=results[cid]; print(f'=== {cid}'); print(r['out'],end=''); [print('[fig]',f.split('/')[-1]) for f in r.get('figs',[])]
