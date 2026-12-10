import sys, importlib.util, nbformat
from nbclient import NotebookClient
spec=importlib.util.spec_from_file_location('cells',sys.argv[1]); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
title=sys.argv[3]
nb=nbformat.v4.new_notebook()
nb.cells.append(nbformat.v4.new_markdown_cell(f"# {title}\n\n머신러닝 기초 학습 블로그 연재의 완성 노트북이에요. 글의 [코드 번호]와 셀이 하나씩 짝지어져 있어요.\n\n**코랩에서 실행한다면** 아래 셀들보다 먼저, 새 셀에 `!pip install koreanize-matplotlib`를 실행해 주세요."))
for cid,t,c in m.CELLS:
    nb.cells.append(nbformat.v4.new_markdown_cell(f"### [코드 {cid}] {t}"))
    nb.cells.append(nbformat.v4.new_code_cell(c))
nb.metadata['kernelspec']={'name':'python3','display_name':'Python 3 (ipykernel)','language':'python'}
nb.metadata['language_info']={'name':'python'}
NotebookClient(nb,timeout=600,kernel_name='python3').execute()
errs=[o for c in nb.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error']
print('errors:',len(errs))
nbformat.write(nb,sys.argv[2]); print('ok')
