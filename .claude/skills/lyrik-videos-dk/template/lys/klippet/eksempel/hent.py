"""python3 hent.py mappe   henter fotoene (StockSnap, CC0, de frie 960 px brede udgaver fra deres CDN, og Burst i 2600 px). StockSnaps egen download-knap afviser robotter efter nogle faa hentninger: lad vaere med at presse den"""
import sys,os,re,subprocess,time,cv2,concurrent.futures as cf
D=sys.argv[1]; os.makedirs(D,exist_ok=True); UA='fotohenter/1.0'
F=dict(kat='EH5ZBYOJAC',publ='ZBFJ7BNZE4',buket='5GPLCQLZID',ansigt='CRHFNXOZMG',par='HU1PR2EYRH',oje='ATX4KHFRHK',straek='1R1KQNBK9W',vej='EIOOTEZ6V4',ryg='HSAGPAGX9W',flaske='9CSVICRXKS',kasket='VPOJ33PDSO',dukke1='EWLKIGUYVR',dukke2='XWPGYDUJ59',dukke3='GOXA4UVCAN',dor='8BJGQWSB7A',blik='RG9FRO0CLN',folk='GPNIAH9UKW',spejl='LZATFX5K7O',stol='E3PW2UR6AE',ramme='MV6XJEPOIF',gaard='CJ2YHAKHQ9',koe='0P8FQ0OJ1B',ild='T8M3Y0WYQ1',is_='R0QKXEQ7DG',solned='99GCXNC4DL',rose='KFA9FCSH5P',fyrv='WLMBCCBJEQ',champ='MXOQTJRF0A',bil='K6RPHZWPLA',paris='W42VMCS7W5',leopard='BNH6HA19CY',mund='UOQEL3GJBA',saks='FOTXQJQPG0',rosevase='7ZFIS2WWHX',bryl='KXCXWFPPXT')
B=dict(kjole='woman-in-red-in-yellow-field',gruppe='group-watches-the-eclipse',knold='hair-in-messy-bun')
def en(k):
    n,i=k; f=f'{D}/{n}.jpg'
    if os.path.exists(f): return n,'har'
    t=f'{D}/_{n}'; I=None
    if n in B: subprocess.run(['curl','-s','-L','-m','60','-A',UA,'-o',t,f'https://burst.shopifycdn.com/photos/{i}.jpg?width=3000&format=pjpg&exif=0&iptc=0']); I=cv2.imread(t)
    else:
        subprocess.run(['curl','-s','-m','30','-A',UA,'-o',t,f'https://cdn.stocksnap.io/img-thumbs/960w/{i}.jpg']); I=cv2.imread(t)
    for q in (t,t+'.ck'):
        if os.path.exists(q): os.remove(q)
    if I is None: return n,'MANGLER'
    s=2600/max(I.shape[:2]); I=cv2.resize(I,None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if s<1 else I; cv2.imwrite(f,I,[1,93]); return n,I.shape[:2]
with cf.ThreadPoolExecutor(1) as ex:
    for r in ex.map(en,{**F,**B}.items()): print(*r,flush=True)
