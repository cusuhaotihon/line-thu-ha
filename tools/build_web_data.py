import json, sys, collections
dtkh_p, scn_p, bundle_p, out_p = sys.argv[1:5]
def num(s):
    s=(s or '').strip()
    if s in ('','-'): return 0
    neg=s.startswith('(')
    s=s.strip('()').replace('.','').replace(',','.')
    try: x=float(s)
    except: return 0
    return -x if neg else x
d=json.load(open(dtkh_p))['values']; s=json.load(open(scn_p))['values']
moc=d[0][7]
scn={r[1]:r for r in s[1:] if len(r)>1}
svc=[]
for r in d[1:]:
    if len(r)<7 or 'Thu Hà' not in r[6] or not r[0].strip(): continue
    sr=scn.get(r[1],[])
    svc.append({'ma':r[1],'ten':r[0],'nhom':r[4] or r[2],'mo_hinh':r[2],'mang':r[3],'kt':r[5],'ns':r[6],'tt':r[7],'xl':r[8],
      'dt':[round(num(r[10+i])) for i in range(24)],'scn':[round(num(sr[10+i])) if len(sr)>10+i else 0 for i in range(24)]})
ids={x['ma'] for x in svc}
agg=collections.defaultdict(lambda:[0,0,0,0])
for r in json.load(open(bundle_p))['values'][1:]:
    if len(r)<9 or r[3] not in ids: continue
    m,y=r[0].split('/'); idx=(int(y)-2025)*12+int(m)-1
    a=agg[(r[3],idx)]; a[0]+=num(r[6]); a[1]+=num(r[7]); a[2]+=num(r[4]); a[3]+=num(r[8])
sl={}
for (ma,idx),a in agg.items():
    sl.setdefault(ma,{'tb':[0]*24,'goi':[0]*24,'ptm':[0]*24,'dt':[0]*24})
    for k,v in zip(['tb','goi','ptm','dt'],a): sl[ma][k][idx]=round(v)
json.dump({'moc':moc,'months':[f'{m:02d}/{y}' for y in (2025,2026) for m in range(1,13)],'svc':svc,'sl':sl},open(out_p,'w'),ensure_ascii=False,separators=(',',':'))
print(len(svc), len(sl), moc)
