import sys, io, contextlib, importlib.util, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
spec=importlib.util.spec_from_file_location('c',sys.argv[1]); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ns={'__show__':lambda *a,**k: plt.close('all')}
for cid,t,code in m.CELLS:
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code.replace('plt.show()','__show__()'),cid,'exec'),ns)
    if cid in ('5-24',): print(cid, buf.getvalue().strip())
    if cid=='5-25': break
fc=ns['fc']; x_val=ns['x_val']; y_val=ns['y_val']; pred=fc.predict(x_val)
np.set_printoptions(linewidth=120)
print('shape',pred.shape,'dtype',pred.dtype, 'ndim', pred.ndim)
print('pred[:10]',pred[:10]); print('y_val[:10]',y_val[:10])
print('x_val shape', x_val.shape)
z=fc.forpass(x_val); print('z shape', z.shape)
for r in range(253,258):
    print(r, np.round(z[r],2), 'argmax', np.argmax(z[r]), 'true', y_val[r])
a=fc.softmax(z)
for r in range(253,258):
    print(r, np.round(a[r],3), a[r].sum())
print('counts', np.bincount(pred, minlength=10))
print(np.round(z[253],1), np.round(a[253],2))
json.dump({'z':{r:z[r].tolist() for r in range(253,258)},'a253':a[253].tolist(),'pred10':pred[:10].tolist(),'y10':y_val[:10].tolist(),'pred_r':pred[253:258].tolist()},open(sys.argv[2],'w'))
for r in range(253,258): print(r, np.round(z[r],1))
print(np.round(a[253],2))
print(repr(pred[:10]), type(pred).__name__)
