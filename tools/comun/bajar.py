"""python3 bajar.py 1946 2:rdnwc6 3:g44tqx ...  numero:clave del archivo que dejo el conector de Drive."""
import glob,shutil,sys
y=sys.argv[1]
for a in sys.argv[2:]:
    n,k=a.split(':'); f=glob.glob(f'/tmp/claude-tool-results/*/*-{k}-*.png'); assert len(f)==1,(a,f); shutil.copy(f[0],f'/home/user/work/planos/94-{int(n):03d}-{y}.png')
print(len(glob.glob(f'/home/user/work/planos/*-{y}.png')))
