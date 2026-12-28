import sys,cv2,glob,numpy as np,os; sys.path.insert(0,'/home/user/---/.claude/skills/lyrik-videos-dk/stile'); import rapper
R=[]
for n in ['cover-03','cover-05','cover-06','cover-08','foto-01','loevinde','rose','b280132660','b219183950']:
    I=cv2.imread(f'klip/{n}.jpg'); q=rapper.fri(I); cv2.imwrite(f'klip/{n}_a.png',q[...,3]); a=q[...,3:]/255.; v=(I*a+np.array([60,110,60])*(1-a)).astype(np.uint8); s=420/v.shape[0]; R.append(cv2.resize(v,(int(v.shape[1]*s),420))); print(n,I.shape)
b=max(sum(r.shape[1] for r in R[:5]),sum(r.shape[1] for r in R[5:])); f=lambda L:(lambda x:np.pad(x,((0,0),(0,b-x.shape[1]),(0,0))))(np.hstack(L)); cv2.imwrite('klip/ark.jpg',np.vstack([f(R[:5]),f(R[5:])]))
