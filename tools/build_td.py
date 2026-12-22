import json, sys
td_p, data_p = sys.argv[1:3]
v=json.load(open(td_p))['values']
out=[]; last={}
for r in v[3:]:
    if len(r)<5 or 'Thu Hà' not in r[4] or not r[1].strip(): continue
    r=[(x or '').strip() for x in r]+['']*26
    o={'dv':r[1],'goi':r[2],'pm':r[3],'lv':r[5],'mh':r[6],'mota':r[7][:300],'buoc':r[8],'bd':r[9],'dk':r[10],'ht':r[11],'kt':r[12],'thang':r[13],'tt':r[14],'dg':r[15],
       'vb_dx':r[18],'vb_pd':r[19],'vb_ht':r[20],'vb_kt':r[21],'vm_vnp':r[22],'kn_vnp':r[23],'vm_media':r[24],'kn_media':r[25]}
    out.append(o)
d=json.load(open(data_p)); d['td']=out; d['td_moc']=v[1][15] if len(v[1])>15 else ''
json.dump(d,open(data_p,'w'),ensure_ascii=False,separators=(',',':'))
print(len(out), d['td_moc'], sum(1 for o in out if o['vm_vnp'] or o['vm_media'] or o['kn_media']))
