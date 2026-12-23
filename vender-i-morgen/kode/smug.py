import sys
from samlet import *
a=[cv2.resize(u8(billede(int(float(t)*FPS))),(540,960),interpolation=cv2.INTER_AREA) for t in sys.argv[2:]]
cv2.imwrite(sys.argv[1],np.hstack(a)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,93])
