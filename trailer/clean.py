"""Cleans the grain out of rendered frames (Open Image Denoise). python3 clean.py in_dir out_dir"""
import ctypes as C,numpy as np,sys,os
from PIL import Image
L=C.CDLL('/usr/local/lib/python3.13/dist-packages/pyoidn/oidn/lib/libOpenImageDenoise.so.2.5.1');v=C.c_void_p;z=C.c_size_t
for n,r,a in(('oidnNewDevice',v,[C.c_int]),('oidnCommitDevice',None,[v]),('oidnNewFilter',v,[v,C.c_char_p]),('oidnNewBuffer',v,[v,z]),('oidnGetBufferData',v,[v]),('oidnSetFilterImage',None,[v,C.c_char_p,v,C.c_int,z,z,z,z,z]),('oidnSetFilterBool',None,[v,C.c_char_p,C.c_bool]),('oidnCommitFilter',None,[v]),('oidnExecuteFilter',None,[v]),('oidnGetDeviceError',C.c_int,[v,C.POINTER(C.c_char_p)])):f=getattr(L,n);f.restype=r;f.argtypes=a
d=L.oidnNewDevice(0);L.oidnCommitDevice(d);S={}
def clean(a):
    h,w=a.shape[:2]
    if (h,w) not in S:
        b=L.oidnNewBuffer(d,w*h*12);o=L.oidnNewBuffer(d,w*h*12);f=L.oidnNewFilter(d,b'RT');L.oidnSetFilterImage(f,b'color',b,3,w,h,0,0,0);L.oidnSetFilterImage(f,b'output',o,3,w,h,0,0,0);L.oidnSetFilterBool(f,b'srgb',True);L.oidnCommitFilter(f);S[h,w]=(f,*(np.ctypeslib.as_array(C.cast(L.oidnGetBufferData(x),C.POINTER(C.c_float)),(h,w,3)) for x in(b,o)))
    f,i,o=S[h,w];i[:]=a;L.oidnExecuteFilter(f);e=C.c_char_p();c=L.oidnGetDeviceError(d,C.byref(e));assert c==0,(c,e.value);return np.clip(o,0,1).copy()
def grade(a):
    '''Film tones wash strong colours out; give the inks back the punch they have in the game.'''
    y=(a@np.array([.2126,.7152,.0722],np.float32))[...,None];a=y+(a-y)*1.28;a=np.clip(a,0,1);return a*.82+.18*a*a*(3-2*a)
if __name__=='__main__':
    os.makedirs(sys.argv[2],exist_ok=True)
    for n in sorted(os.listdir(sys.argv[1])):
        if n.endswith('.png'):a=np.asarray(Image.open(f'{sys.argv[1]}/{n}').convert('RGB'),np.float32)/255;Image.fromarray((np.clip(grade(clean(a)),0,1)*255+.5).astype('u1')).save(f'{sys.argv[2]}/{n}')
