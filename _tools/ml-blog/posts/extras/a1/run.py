import sys, numpy as np
sys.path.insert(0, sys.argv[1]); from model import *
np.set_printoptions(precision=2, suppress=True, linewidth=150)
r = RandomInitNetwork(l2=0.01); r.fit(xtr, y_train, x_val=xva, y_val=y_val, epochs=500)
print('rand score', r.score(xva, y_val))
r.forpass(xtr); A = r.a1
print('A1 shape', A.shape); print(A[:6]); print('y', y_train[:6])
print('pred', (r.forpass(xtr[:6])>0).ravel())
d = DualLayer(l2=0.01); d.fit(xtr, y_train, x_val=xva, y_val=y_val, epochs=20000)
print('dual score', d.score(xva, y_val)); d.forpass(xtr); print(d.a1[:6])
np.save(sys.argv[1]+'/A_rand.npy', A); np.save(sys.argv[1]+'/A_dual.npy', d.a1); np.save(sys.argv[1]+'/y.npy', y_train)
np.save(sys.argv[1]+'/w2.npy', r.w2)
print('w2', r.w2.ravel())
