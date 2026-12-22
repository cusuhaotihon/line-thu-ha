"""Dựng lại index.html và version.json từ dữ liệu thô tải từ Google Sheets.

Cách dùng (chạy ở thư mục gốc repo):
  python3 tools/build.py <thư mục dữ liệu thô>

Thư mục dữ liệu thô cần 4 tệp JSON dạng {"values": [[...], ...]}:
  dtkh.json   tab "(1) DTKH"   vùng A2:AK  (dòng 2 là dòng tổng + mốc ở cột H)
  scn.json    tab "(2) SCN"    vùng A2:AK
  bundle.json tab "BUNDLE RAW" vùng A1:I
  td.json     tab "2026 Tn" mới nhất của bảng theo dõi, vùng A1:Z
"""
import json, os, subprocess, sys, hashlib, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tools = os.path.join(root, 'tools')
raw = os.path.abspath(sys.argv[1])
data = os.path.join(raw, 'data.json')
py = [sys.executable, '-I']
subprocess.run(py + [os.path.join(tools, 'build_web_data.py'), *(os.path.join(raw, f) for f in ('dtkh.json', 'scn.json', 'bundle.json')), data], check=True)
subprocess.run(py + [os.path.join(tools, 'build_pkg.py'), os.path.join(raw, 'bundle.json'), data], check=True)
subprocess.run(py + [os.path.join(tools, 'build_td.py'), os.path.join(raw, 'td.json'), data], check=True)
d = open(data, encoding='utf-8').read()
dj = json.loads(d)
if len(dj.get('svc', [])) < 20:
    sys.exit('Dữ liệu quá ít dịch vụ, dừng lại để không ghi đè web: %d' % len(dj.get('svc', [])))
tpl = open(os.path.join(tools, 'template.html'), encoding='utf-8').read()
build = hashlib.sha1((d + tpl).encode()).hexdigest()[:12]
old = os.path.join(root, 'version.json')
if os.path.exists(old) and json.load(open(old)).get('build') == build:
    print('Không có thay đổi dữ liệu hay giao diện.'); sys.exit(0)
t = open(os.path.join(tools, 'template.html'), encoding='utf-8').read()
html = t.replace('/*__DATA__*/null', d).replace("/*__BUILD__*/'dev'", json.dumps(build))
open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(html)
ver = {'build': build, 'moc': dj.get('moc', ''), 'td_moc': dj.get('td_moc', ''),
       'built_at': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%d/%m/%Y %H:%M')}
json.dump(ver, open(old, 'w', encoding='utf-8'), ensure_ascii=False)
print('Đã dựng bản mới:', ver)
