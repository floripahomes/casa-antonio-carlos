"""Gera a imagem de preview de compartilhamento: python3 tools/gerar_og.py "R$ 1.250.000" img/og-casa.jpg"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
preco, saida = sys.argv[1], sys.argv[2]
W,H=1200,630; FD='/usr/share/fonts/opentype/inter/'
f=lambda n,sz: ImageFont.truetype(FD+n,sz)
src=Image.open(os.path.join(ROOT,'img/banner1.jpg')).convert('RGB')
sc=H/(src.height*0.86); bg=src.resize((int(src.width*sc),int(src.height*sc)),Image.LANCZOS)
oy=int(bg.height*0.08); bg=bg.crop((0,oy,bg.width,oy+H))
canvas=np.zeros((H,W,3),np.float32); canvas[:]=(15,21,19)
x0=W-bg.width+130; b=np.array(bg).astype(np.float32); xs=max(0,x0); part=b[:, xs-x0:xs-x0+(W-xs)]
canvas[:,xs:xs+part.shape[1]]=part
m=np.clip((np.arange(W)[None,:,None]-420)/280,0,1); canvas=canvas*m+np.array([15,21,19])*(1-m)
im=Image.fromarray(canvas.clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im)
logo=Image.open(os.path.join(ROOT,'img/logo-a2n.png')).convert('RGBA'); logo.thumbnail((78,78),Image.LANCZOS); im.alpha_composite(logo,(56,44))
d.text((56+logo.width+16,52),'A2N',font=f('InterDisplay-Bold.otf',30),fill='white')
d.text((56+logo.width+16,88),'Construtora e Incorporadora',font=f('Inter-Medium.otf',18),fill=(217,212,204))
d.text((56,160),'Linda casa',font=f('InterDisplay-ExtraBold.otf',62),fill='white')
d.text((56,228),'à venda em',font=f('InterDisplay-ExtraBold.otf',62),fill='white')
d.text((56,296),'Antônio Carlos – SC',font=f('InterDisplay-ExtraBold.otf',54),fill=(201,140,88))
d.text((56,382),'Lote 360 m² · 165 m² construídos',font=f('InterDisplay-SemiBold.otf',25),fill='white')
d.text((56,418),'Piscina · 3 dorms (1 suíte) · 2 vagas',font=f('InterDisplay-SemiBold.otf',25),fill='white')
pf=f('InterDisplay-ExtraBold.otf',42); tw=d.textlength(preco,font=pf)
d.rounded_rectangle((56,480,56+tw+52,552),radius=36,fill=(201,140,88)); d.text((82,487),preco,font=pf,fill=(26,18,11))
d.text((56,566),'Entrega fev/2027 · Aceita financiamento, carro e permuta',font=f('Inter-Medium.otf',19),fill=(200,196,190))
im.convert('RGB').save(os.path.join(ROOT,saida),quality=86,optimize=True,progressive=True)
print('ok',saida)
