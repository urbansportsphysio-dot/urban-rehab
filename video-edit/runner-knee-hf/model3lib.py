import numpy as np
W, H = 1080, 1920
def mmask(im):
    f = im.astype(np.float32)/255; mx = f.max(-1); mn = f.min(-1); s = (mx-mn)/(mx+1e-6)
    r,g,b = f[...,0],f[...,1],f[...,2]
    y = (s > 0.62) & (r > 0.6) & (g > 0.55*r) & (b < 0.35*r)
    ys,xs = np.nonzero(y)
    if len(xs) < 800: return y, None
    x0,x1 = np.percentile(xs,1),np.percentile(xs,99); y0,y1 = np.percentile(ys,1),np.percentile(ys,99)
    wht = (mn > 0.72) & (s < 0.15)
    reg = np.zeros_like(y); reg[int(y1-80):int(min(H,y1+300)), int(max(0,x0-60)):int(min(W,x1+220))] = True
    m = y | (wht & reg)
    return m, (int(x0),int(y0),int(x1),int(y1))
