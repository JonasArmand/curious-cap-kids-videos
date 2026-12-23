import cv2,numpy as np,glob,sys
f=[cv2.resize(cv2.imread(x),(240,427),interpolation=3) for x in sorted(glob.glob('st_*.jpg'))]; n=11; f+=[f[0]*0]*(-len(f)%n)
cv2.imwrite('/tmp/h.jpg',np.vstack([np.hstack(f[i:i+n]) for i in range(0,len(f),n)]))
