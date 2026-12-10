import sys, koreanize_matplotlib, os, glob
from PIL import Image, ImageDraw, ImageFont
src,dst=sys.argv[1],sys.argv[2]
fp=[f for f in glob.glob(os.path.dirname(koreanize_matplotlib.__file__)+'/**/*.ttf',recursive=True) if 'Bold' in f] or glob.glob(os.path.dirname(koreanize_matplotlib.__file__)+'/**/*.ttf',recursive=True)
font=ImageFont.truetype(fp[0],34); small=ImageFont.truetype(fp[0],28)
im=Image.open(src).convert('RGB'); W,H=im.size
c=Image.new('RGB',(W+760,H),'white'); c.paste(im,(0,0)); d=ImageDraw.Draw(c)
R=(214,69,69)
def box(x0,y0,x1,y1): d.rounded_rectangle((x0,y0,x1,y1),radius=10,outline=R,width=6)
def label(y,text,fromx):
    d.line((fromx,y,W+40,y),fill=R,width=4); d.text((W+55,y-22),text,fill=R,font=font)
box(196,40,1758,380); label(120,'① 코드 셀: 여기에 코드를 입력해요',1758)
box(66,48,192,96); d.line((130,96,130,230),fill=R,width=4); d.text((20,236),'② 실행 번호',fill=R,font=small)
box(180,380,430,524); label(452,'③ 실행 결과 (출력)',430)
box(186,910,1292,1822); label(1360,'④ 그래프도 셀 바로 아래에 나와요',1292)
c.save(dst); print(fp[0], c.size)
