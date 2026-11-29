#!/usr/bin/env python3
"""Gulzor bir faylli ilovasi uchun CI tekshiruvi.

Skript HTML tuzilishi, meta ma'lumotlar, bitta fayl talabi va
ichki JavaScript mavjudligini tekshiradi. JavaScript sintaksisi
alohida `node --check` qadamida tekshiriladi.
"""
import os
import re
import sys

HTML_PATH = "index.html"
JS_PATH = "app.inline.js"

errors = []
warnings = []


def check(condition, message):
    if not condition:
        errors.append(message)


def warn(condition, message):
    if not condition:
        warnings.append(message)


if not os.path.exists(HTML_PATH):
    print("XATO: index.html topilmadi")
    sys.exit(1)

html = open(HTML_PATH, encoding="utf-8").read()
size_mb = os.path.getsize(HTML_PATH) / 1024 / 1024

check(html.lstrip().lower().startswith("<!doctype html>"), "DOCTYPE e'lon qilinmagan")
check('lang="uz"' in html, "html lang=\"uz\" atributi yo'q")
check("<title>" in html and "Gulzor" in html, "Sarlavha (title) noto'g'ri")
check('name="viewport"' in html, "viewport meta teg yo'q")
check('name="description"' in html, "description meta teg yo'q")
check('id="root"' in html, "root konteyner yo'q")
check('id="modal-root"' in html, "modal-root konteyner yo'q")
check('id="toast-wrap"' in html, "toast-wrap konteyner yo'q")
check("</html>" in html, "html yopilmagan")

images = len(re.findall(r"data:image/jpeg;base64,", html))
check(images >= 14, f"ichki rasmlar yetarli emas: {images} ta (kamida 14 ta kerak)")

external_scripts = re.findall(r'<script[^>]+src="([^"]+)"', html)
check(not external_scripts, f"tashqi script topildi: {external_scripts}")
check('src="assets/' not in html, "tashqi assets/ rasmlari qolgan")
check("http://" not in html.replace("http://www.w3.org", ""), "xavfsiz bo'lmagan http:// havola bor")

check("const IMAGES" in html, "IMAGES xaritasi topilmadi")
check("function renderPage" in html, "router funksiyasi topilmadi")
check("gulzor_db_v3" in html, "localStorage kaliti topilmadi")
check("TODO" not in html, "TODO izohi qolgan")
check("Lorem ipsum" not in html, "Lorem ipsum matni qolgan")

scripts = re.findall(r"<script>([\s\S]*?)</script>", html)
check(len(scripts) == 1, f"inline script soni 1 bo'lishi kerak, hozir {len(scripts)}")
if scripts:
    js = scripts[0]
    open(JS_PATH, "w", encoding="utf-8").write(js)
    check(len(js) > 40000, "JavaScript hajmi kutilganidan kichik")
    check(js.count("{") == js.count("}"), "JavaScriptda figurali qavslar balansi buzilgan")
    check(js.count("(") == js.count(")"), "JavaScriptda qavslar balansi buzilgan")
    warn("console.log(" not in js, "kodda console.log qolgan")

check(size_mb > 1.0, f"fayl hajmi kutilganidan kichik: {size_mb:.2f} MB")

print("=" * 56)
print("GULZOR CI — HTML TEKSHIRUVI")
print("=" * 56)
print(f"Fayl hajmi      : {size_mb:.2f} MB")
print(f"Ichki rasmlar   : {images} ta")
print(f"Inline script   : {len(scripts)} ta")
for w in warnings:
    print(f"OGOHLANTIRISH   : {w}")
if errors:
    print("-" * 56)
    for e in errors:
        print(f"XATO            : {e}")
    print(f"\nNatija: {len(errors)} ta xato topildi")
    sys.exit(1)
print("Natija          : barcha tekshiruvlar muvaffaqiyatli o'tdi")
print("=" * 56)
