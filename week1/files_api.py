# م3 — AI Python، الموديول 3 + 4: Files و CSV و Packages و Web APIs
# دي أهم مهمة في الأسبوع الأول — ده شغل الـ AI Engineering اليومي:
# تقرأ ملف، تنظفه، تنادي API، ترجع نتيجة نظيفة.
# شغّل من مجلد week1:
#   python files_api.py
# الدليل إنها خلصت: ملف output/cleaned.json موجود، وفيه الحجوزات النظيفة بس،
# والسكربت طبع عدد الصفوف قبل وبعد التنظيف.
# ملحوظة: السكربت ده بـ stdlib بس (csv + json + urllib) — مفيش pip install.

import csv
import json
import urllib.request
from pathlib import Path

CSV_PATH = Path(__file__).parent / "clients.csv"
OUT_PATH = Path(__file__).parent / "output" / "cleaned.json"
# API عام مجاني من غير مفتاح — بنجيب منه بيانات إضافية وندمجها
API_URL = "https://jsonplaceholder.typicode.com/users"


def read_csv(path):
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)



def clean_rows(rows):
    """نظّف الصفوف: احذف أي صف ناقصه اسم المريض أو التليفون،
    وشيل المسافات الزيادة من الاسم والخدمة. TODO: نفّذ هنا."""
    the_clean_rows = []
    is_minse = False
    for row in rows:
        for value in [row['patient'], row['phone']]:
            if value.strip() == "":
                is_minse = True
        if not is_minse:
            row['patient'] = row['patient'].strip()
            row['service'] = row['service'].strip()
            the_clean_rows.append(row)
        is_minse = False
    return the_clean_rows

def fetch_api(url):
    """نادي الـ Web API ورجّع الـ JSON. TODO: نفّذ بـ urllib.request."""
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read())


def main():
    rows = read_csv(CSV_PATH)
    print(f"صفوف قبل التنظيف: {len(rows)}")
    cleaned = clean_rows(rows)
    print(f"صفوف بعد التنظيف: {len(cleaned)}")
    # TODO: نادي الـ API، وخد أول 3 users منه، وضمّ اسم كل واحد كـ "assigned_to"
    # على أول 3 حجوزات نظيفة — دي خطوة الدمج اللي بتحصل في أي نظام RAG أو أتمتة.
    users = fetch_api(API_URL)
    for booking, user in zip(cleaned, users[:3]):
        booking["assigned_to"] = user["name"]
    OUT_PATH.parent.mkdir(exist_ok=True)
    OUT_PATH.write_text(json.dumps(cleaned, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"اتكتب في: {OUT_PATH} — م3 خلصت، دوس Complete على هدف م3")


if __name__ == "__main__":
    main()
