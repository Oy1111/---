"""python3 masker.py navn ...   klipper personen eller tingen fri: f/NAVN.jpg -> a/NAVN.png (alfa)"""
import sys,cv2,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../stile')); import rapper
os.makedirs('a',exist_ok=True)
for n in sys.argv[1:]:
    I=cv2.imread(f'f/{n}.jpg'); I=cv2.imread(f'r/{n}.jpg') if I is None else I; q=rapper.fri(I); cv2.imwrite(f'a/{n}.png',q[...,3])
