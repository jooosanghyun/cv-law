#!/usr/bin/env python3
"""archive/Law_Monitoring_YYYYMMDD.html 목록을 읽어 index.html의 DATES·MARKS를 갱신한다.

- DATES: 발행된 날짜(최신순)
- MARKS: 각 호의 <meta name="key-changes" content="N"> 값(시행·공포 등 핵심 변동 건수). 0이면 점 표시 안 함.
사용: python3 build_index.py
"""
import json, pathlib, re

root = pathlib.Path(__file__).resolve().parent
files = sorted(root.glob("archive/Law_Monitoring_*.html"), reverse=True)
dates, marks = [], {}
for f in files:
    m = re.search(r"Law_Monitoring_(\d{8})\.html$", f.name)
    if not m:
        continue
    d = m.group(1)
    dates.append(d)
    km = re.search(r'<meta name="key-changes" content="(\d+)"', f.read_text(encoding="utf-8"))
    if km and int(km.group(1)) > 0:
        marks[d] = int(km.group(1))

if not dates:
    raise SystemExit("archive에 발행본이 없습니다.")

idx = root / "index.html"
s = idx.read_text(encoding="utf-8")
s = re.sub(r"  var DATES = .*?; // @@DATES@@[^\n]*",
           "  var DATES = " + json.dumps(dates) + "; // @@DATES@@ (build_index.py가 자동 갱신)", s)
s = re.sub(r"  var TATA = .*?; // @@MARKS@@[^\n]*",
           "  var TATA = " + json.dumps(marks) + "; // @@MARKS@@ { YYYYMMDD: 핵심 변동 건수 } — 캘린더 점 마커 (build_index.py가 자동 갱신)", s)
idx.write_text(s, encoding="utf-8")
print(f"index.html 갱신: {len(dates)}개 호, 최신 {dates[0]}, 점 표시 {len(marks)}일")
