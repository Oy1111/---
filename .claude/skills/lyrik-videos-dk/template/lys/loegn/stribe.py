"""python3 stribe.py ud.jpg trin start  : striben y 1360-1530 for hver trin'te billede"""
import sys, cv2, numpy as np, film as F
ud, trin, a = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); R = []
for n in range(a, 1642, trin):
    I = (np.clip(F.billede(n)[1360:1530, 270:810, ::-1], 0, 1) * 255).astype(np.uint8); I = cv2.resize(I, (270, 85), interpolation=cv2.INTER_AREA); cv2.putText(I, str(n), (3, 12), 0, .4, (0, 200, 255), 1); R.append(I)
while len(R) % 7: R.append(R[0] * 0)
cv2.imwrite(ud, np.vstack([np.hstack(R[i:i + 7]) for i in range(0, len(R), 7)]), [1, 92])
