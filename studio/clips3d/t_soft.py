import os,sys,re,time
os.environ['SIDE']='2d'; sys.argv=['comp.py',sys.argv[1]]
src=open('/home/claude/v3/comp.py').read(); a=src.index('def soft():'); b=src.index('SOFT = soft()'); 
from ov import *
import cv2
name=sys.argv[1]; clip,tl=load(name); NF=tl.NF; WD=f'{ROOT}/work/{name}'; FR='fr'; t=time.time()
if os.path.exists(WD+'/soft.txt'): os.rename(WD+'/soft.txt',WD+'/soft_.txt')
exec(src[a:b]); print(name, soft(), open(WD+'/soft_auto.txt').read(), round(time.time()-t,1),'s')
