import sys,cv2,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','stile')); import rapper
for n in sys.argv[1:]:
    I=cv2.imread(f'fo/{n}.jpg'); h,w=I.shape[:2]; s=min(1,2000/max(h,w)); I=cv2.resize(I,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); cv2.imwrite(f'fo/{n}.png',rapper.fri(I)); print(n,I.shape,flush=True)
