import sys, json, re, importlib.util
tpl, cells_py, res_json, out = sys.argv[1:5]
spec=importlib.util.spec_from_file_location('cells',cells_py); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
cells={cid:(t,c) for cid,t,c in m.CELLS}; res=json.load(open(res_json))
s=open(tpl).read(); used=set()
def cell(mo):
    cid=mo.group(1); t,c=cells[cid]; used.add(cid)
    return f'```python\n{c}\n```\n{{: file="[코드 {cid}] {t}" }}'
def outp(mo):
    cid=mo.group(1); o=res[cid]['out'].rstrip('\n'); assert o, cid
    return f'```text\n{o}\n```\n{{: file="실행 결과" }}'
s=re.sub(r'@@CELL ([0-9-]+)@@',cell,s); s=re.sub(r'@@OUT ([0-9-]+)@@',outp,s)
assert '@@' not in s
missing=[c for c in cells if c not in used]; print('missing cells:',missing)
open(out,'w').write(s); print('written', len(s.splitlines()), 'lines')
