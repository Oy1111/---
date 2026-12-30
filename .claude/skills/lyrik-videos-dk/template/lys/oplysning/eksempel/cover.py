import cv2,numpy as np,sys; sys.path.insert(0,'sr'); from opskaler import op
I=cv2.imread('link/cover_uden_kant.jpg'); q=I[222:350,152:322].copy(); q[0:34,128:]=q[34:36,128:].mean(0)[None]; q[30:50,140:]=cv2.GaussianBlur(q[30:50,140:],(0,0),3); O=op(q); cv2.imwrite('f/cover.jpg',O); print(O.shape)
