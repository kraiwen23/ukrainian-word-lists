"""Строит words_valid.txt из hunspell uk_UA (MPL 1.1, LibreOffice/dict_uk):
все словоформы из 5 букв (развёртка SFX-правил). Запуск: python3 build_words.py uk.dic uk.aff [довжина=5]
(6 → words_valid6.txt для режиму «Буквиця 6»)"""
import re, sys
dic, aff = sys.argv[1], sys.argv[2]
L = int(sys.argv[3]) if len(sys.argv) > 3 else 5
ok = re.compile(r"^[абвгґдеєжзиіїйклмнопрстуфхцчшщьюя]{%d}$" % L)
rules = {}
for line in open(aff, encoding="utf-8"):
    p = line.split()
    if len(p) >= 5 and p[0] == "SFX":
        flag, strip, add, cond = p[1], p[2], p[3].split("/")[0], p[4]
        strip = "" if strip == "0" else strip
        add = "" if add == "0" else add
        rules.setdefault(flag, []).append((strip, add, re.compile("(?:" + cond + ")$") if cond != "." else None))
words = set()
for i, line in enumerate(open(dic, encoding="utf-8", errors="ignore")):
    if i == 0: continue
    line = line.split("\t")[0].strip()
    if line.startswith("+") and "=" in line: line = line.split("=", 1)[1]
    w, _, flags = line.partition("/")
    w = w.replace("’", "'")
    if w != w.lower(): continue
    if ok.match(w): words.add(w)
    if not flags or not (3 <= len(w) <= L + 4): continue
    for f in flags:
        for strip, add, cond in rules.get(f, ()):
            if strip and not w.endswith(strip): continue
            if cond and not cond.search(w): continue
            form = (w[: len(w) - len(strip)] if strip else w) + add
            if ok.match(form): words.add(form)
open("projects/slovo-dnya/words_valid%s.txt" % ("" if L == 5 else L), "w").write("\n".join(sorted(words)) + "\n")
print(len(words))
