import json,sys,gzip,struct
VV=sys.argv[1];OUT=sys.argv[2];h=json.load(open(f'web_{VV}.json'));v=json.load(open(f'veg_{VV}.json'));a=open(f'lis_{VV}.bin','rb').read();p=open(f'veg_{VV}.bin','rb').read()
a+=b'\0'*(-len(a)%8);p+=b'\0'*(-len(p)%8)
T=json.dumps({'pieces':h['m'],'doors':h['doors']+[['y',7.9,4.55,.15]],'plantes':v['veg'],'na':len(a)},separators=(',',':')).encode();T+=b' '*(-(len(T)+4)%8)
z=gzip.compress(struct.pack('<I',len(T))+T+a+p,9,mtime=0);open(f'{OUT}/{VV}.bin','wb').write(z);print(VV,len(z)//1024,'Ko')
