from dec import *
import cv2
a=decode("DJI_0077",1)
print(a.shape)
idx=[0,20,40,58,60,82,90]
tiles=[cv2.putText(a[i].copy(),str(i),(10,40),0,1.2,(255,255,0),3) for i in idx]
tiles.append(a[30])
rows=[np.hstack(tiles[i:i+2]) for i in range(0,8,2)]
cv2.imwrite("s0.jpg",cv2.cvtColor(np.vstack(rows),cv2.COLOR_RGB2BGR))
