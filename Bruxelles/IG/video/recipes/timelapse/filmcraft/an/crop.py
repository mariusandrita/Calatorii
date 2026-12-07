from dec import *
import cv2
a=decode("DJI_0077",1)
c=a[20][200:320,250:420]
cv2.imwrite("c20.png",cv2.cvtColor(cv2.resize(c,None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC),cv2.COLOR_RGB2BGR))
