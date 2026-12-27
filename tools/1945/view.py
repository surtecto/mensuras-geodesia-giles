import sys; from PIL import Image; Image.MAX_IMAGE_PIXELS=None
# view.py n maxdim [x0 y0 x1 y1 fracciones] [rot]
n=int(sys.argv[1]); m=int(sys.argv[2]); im=Image.open(f'/home/user/work/planos/94-{n:03d}-1945.png').convert('L')
if len(sys.argv)>6: 
    f=list(map(float,sys.argv[3:7])); W,H=im.size; im=im.crop((int(f[0]*W),int(f[1]*H),int(f[2]*W),int(f[3]*H)))
if len(sys.argv)>7: im=im.rotate(int(sys.argv[7]),expand=True)
print(im.size,end=' '); k=m/max(im.size); im=im.resize((int(im.size[0]*k),int(im.size[1]*k)),Image.LANCZOS); im.save(f'/home/user/work/v{n}.png'); print(im.size)
