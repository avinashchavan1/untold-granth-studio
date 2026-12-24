"""True colours back after rendering: a person whom a very strong light washed out (M22R shot G7: Karna's face almost white, his dhoti pink). In a shot: K(..., unwash=dict()) or D(..., unwash=dict(gm=1, tint=(1, 1, 1))) for the cloth only. The cure is a weaker light BEFORE rendering; this saves a render."""
import cv2,numpy as np
def unwash(c,a,gm=1.35,tint=(.62,.78,.92),red=1.45,hue=(27,37),face=None):
    """c = colours 0..1 BGR of one person: skin that strong light washed out gets its brown back, pale red cloth its red; gold (yellower) and dark parts stay"""
    c=c.astype('f'); mx=c.max(2); mn=c.min(2); df=np.maximum(mx-mn,1e-4); sat=df/np.maximum(mx,1e-3); B,G,R=c[...,0],c[...,1],c[...,2]
    h=np.where(mx==R,((G-B)/df)*60,200.); warm=(mx==R); hs=cv2.GaussianBlur((h*warm).astype('f'),(0,0),1.2)/np.maximum(cv2.GaussianBlur(warm.astype('f'),(0,0),1.2),1e-3)
    if face:   # (x, y, rx, ry) 0..1 of the picture: pale skin can be as yellow as gold, so round the face everything warm counts as skin
        H,W=mx.shape; y,x=np.mgrid[0:H,0:W].astype('f'); z=np.clip((1.12-np.hypot((x/W-face[0])/face[2],(y/H-face[1])/face[3]))/.24,0,1); hue=(hue[0]+z*(33-hue[0]),hue[1]+z*(43-hue[1]))
    lit=np.clip((mx-.35)/.3,0,1); m=lit*warm*np.clip((hue[1]-hs)/(hue[1]-hue[0]),0,1)*np.clip((hs-6)/6,0,1)*np.clip((.66-sat)/.15,0,1)
    r=lit*warm*np.clip((12-np.abs(hs))/6,0,1)*np.clip((sat-.25)/.15,0,1)
    m=cv2.GaussianBlur(cv2.medianBlur(m.astype('f'),5),(0,0),1.6)[...,None]; r=cv2.GaussianBlur(r.astype('f'),(0,0),1.2)[...,None]*(1-m)
    d=c**gm*np.array(tint,'f'); e=np.dstack([c[...,0]**(red+.35),c[...,1]**(red+.35),c[...,2]**1.25]); return c*(1-m-r)+d*m+e*r
