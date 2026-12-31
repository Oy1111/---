"""gør coverets papir, hovedet, sparen og personerne klar. python3 pynt1.py papir|folk"""
import sys,os,cv2,numpy as np
S=os.environ.get('LYS_ROD',os.getcwd()); SK=os.path.normpath(os.path.join(os.path.dirname(os.path.realpath(__file__)),'..','..','..','..'))+'/'; sys.path[:0]=[SK+'template/lys/cover',SK+'stile']
W=S+'/w/'
def papir(n):
    import cover
    C=cv2.imread(W+'cover.jpg'); g=np.zeros(C.shape[:2],np.uint8)
    if n=='hvid': K=C[:,6:462]; g=g[:,6:462]; g[:175,:120]=1; g[380:620,380:]=1                # hvid halvdel uden A, spar og hoved
    else: K=C[:,480:994]; g=g[:,480:994]; g[380:620,:90]=1; g[830:,390:]=1; g[930:,:60]=1
    B=cover.bund(K,g,1240,2080,skala=1.35,bl=250,ov=110,frø=5 if n=='hvid' else 8); cv2.imwrite(W+n+'.png',B); print(n,B.mean((0,1)))
def form():
    C=cv2.imread(W+'cover.jpg',0).astype(np.float32); C=cv2.resize(C,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); C=cv2.GaussianBlur(C,(0,0),4)
    x=int(1000*339.5/720*4)
    U=C[1540:2420,1560:2240]; m=np.zeros_like(U); s=x-1560; m[:,:s]=(U[:,:s]<128); m[:,s:]=(U[:,s:]>128); m=m.astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((61,61),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); k=1+st[1:,4].argmax(); m=(l==k).astype(np.float32); x0,y0,w,h=st[k][:4]
    print('hoved',x0,y0,w,h,'midte',s-x0); a=cv2.GaussianBlur(m,(0,0),5); a=np.clip((a-.5)*3+.5,0,1); P=20; q=a[y0-P:y0+h+P,x0-P:x0+w+P]; cv2.imwrite(W+'hoved.png',(q*255).astype(np.uint8)); open(W+'hoved.txt','w').write(f'{s-x0+P} {q.shape[1]} {q.shape[0]}')
    U=C[int(1000*50/720*4):int(1000*115/720*4),int(1000*17/720*4):int(1000*75/720*4)]; a=np.clip((128-U)/60+.5,0,1); y,xx=np.where(a>.5); q=a[y.min()-10:y.max()+10,xx.min()-10:xx.max()+10]; cv2.imwrite(W+'spar.png',(q*255).astype(np.uint8)); print('spar',q.shape)
def folk():
    from rapper import fri
    for n,f in dict(ham='rap/foto-01.jpg',mand='foto/kortmand.jpg',dame='foto/laeber.jpg',krone='ai/krone.png').items():
        I=cv2.imread(f'{S}/{f}'); 
        try: r=fri(I); print(n,I.shape,type(r),getattr(r,'shape',None)); cv2.imwrite(W+n+'.png',r)
        except Exception as e: print(n,'fejl',e)
if __name__=='__main__':
    m=sys.argv[1]; papir(sys.argv[2]) if m=='papir' else form() if m=='form' else folk()
