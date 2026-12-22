import json, sys, collections
bundle_p, data_p = sys.argv[1:3]
def num(s):
    s=(s or '').strip()
    if s in ('','-'): return 0
    return float(s.replace('.','').replace(',','.'))
d=json.load(open(data_p)); ids={s['ma'] for s in d['svc']}
pk=collections.defaultdict(lambda:{'tb':[0]*24,'goi':[0]*24,'dt':[0]*24})
for r in json.load(open(bundle_p))['values'][1:]:
    if len(r)<9 or r[3] not in ids: continue
    m,y=r[0].split('/'); i=(int(y)-2025)*12+int(m)-1
    x=pk[(r[3],r[1].strip())]; x['tb'][i]+=round(num(r[6])); x['goi'][i]+=round(num(r[7])); x['dt'][i]+=round(num(r[8]))
out=collections.defaultdict(list)
for (ma,g),x in pk.items(): out[ma].append({'g':g,**x})
d['pkg']=out
json.dump(d,open(data_p,'w'),ensure_ascii=False,separators=(',',':'))
print(len(pk), {k:len(v) for k,v in out.items()})
