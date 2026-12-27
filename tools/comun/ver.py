"""python3 ver.py 1946 n x0 y0 x1 y1 (px de una imagen de ancho W) W [giro] -> v.png"""
import sys; from PIL import Image; Image.MAX_IMAGE_PIXELS=None
y,n,x0,y0,x1,y1,W=map(int,sys.argv[1:8]); im=Image.open(f'/home/user/work/planos/94-{n:03d}-{y}.png').convert('L'); k=im.size[0]/W; print(im.size)
a=im.crop([int(k*t) for t in(x0,y0,x1,y1)]); 
if len(sys.argv)>8: a=a.rotate(int(sys.argv[8]),expand=True)
a.thumbnail((2000,1400),Image.LANCZOS); a.save(f'/home/user/work/v{n}.png')
