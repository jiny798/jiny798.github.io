import sys, unicodedata, importlib.util
spec=importlib.util.spec_from_file_location('c',sys.argv[1]); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def w(s): return sum(2 if unicodedata.east_asian_width(c) in 'WF' or c in '①②③④⑤⑥⑦⑧⑨' else 1 for c in s)
for cid,t,c in m.CELLS:
    for l in c.split('\n'):
        if w(l)>79: print(cid, w(l), l)
