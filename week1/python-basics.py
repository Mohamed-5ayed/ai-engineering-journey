# م2 — AI Python، الموديول 1 + 2: مراجعة سريعة
# Variables / Functions / Loops / Dictionaries / Lists — في سياق الـ AI
# الهدف: 5 تمارين محلولة. نفّذ كل دالة تحت، وشغّل الملف:
#   python week1/python-basics.py
# لو طبع "كل التمارين صح" يبقى م2 خلصت — انسخ الملف لريبو ai-engineering-journey
# ملحوظة: دي مراجعة سريعة بس، لأن Python عندك قوي أصلاً — المفروض تخلص في مساء واحد.

# ---------- تمرين 1: حاسبة تكلفة التوكنز ----------
# اكتب دالة estimate_cost(text, price_per_1m=0.15) ترجع تكلفة الدولار.
# تقدير التوكنز: عدد الكلمات * 1.3 (تقريب شائع)، والناتج يتقسم على مليون ويتضرب في السعر.
# مثال: نص من 100 كلمة بسعر 0.15 دولار/مليون توكن ≈ 0.0000195 دولار.
def estimate_cost(text, price_per_1m=0.15):
    # TODO: نفّذ هنا
    words_list = text.split()
    words_number = len(words_list)
    tokens = words_number * 1.3
    cost = tokens / 1000000 * price_per_1m
    return cost


# ---------- تمرين 2: فلتر روتيني قبل الـ AI ----------
# اكتب دالة is_routine(message) ترجع True لو السؤال روتيني (سعر / مواعيد / عنوان / حجز)،
# و False لو معقّد (شكوى / تشخيص / سؤال مفتوح). استخدم كلمات مفتاحية عربي.
ROUTINE_KEYWORDS = ["سعر", "بكام", "مواعيد", "عنوان", "فين", "حجز", "احجز", "متاح"]
def is_routine(message):
    # TODO: نفّذ هنا
    words_list = message.split()
    for word in words_list:
        if word in ROUTINE_KEYWORDS:
            return True
    return False


# ---------- تمرين 3: الرد من الشيت بدل الـ AI ----------
# عندك قائمة أسعار (list of dicts). اكتب دالة answer_from_sheet(question, prices)
# ترجع سعر المنتج لو اسمه موجود في السؤال، وإلا ترجع None (يعني السؤال يروح للـ AI).
PRICES = [
    {"product": "بيتزا", "price": 120},
    {"product": "برجر", "price": 95},
    {"product": "شاورما", "price": 80},
]
def answer_from_sheet(question, prices=PRICES):
    # TODO: نفّذ هنا
    words = question.split()
    for j in range(len(prices)):
        for word in words:
            if prices[j]["product"] in word:
                return prices[j]["price"]
    return None


# ---------- تمرين 4: تنظيف طلب عميل (dict + validation) ----------
# اكتب دالة clean_order(order) تاخد dict فيه name و item و qty، وترجع dict نظيف:
# الاسم من غير مسافات زيادة، والكمية int، ولو حقل ناقص أو الكمية مش رقم ارفع ValueError.
def clean_order(order):
    # TODO: نفّذ هنا
    # Check Exicting
    if "name" in order and "item" in order and "qty" in order :
        # Clean The Name
        name = order["name"].strip()
        order["name"] = name

        # Convert to Int
        try:
            num = int(order["qty"])
            order["qty"] = num
        except:
            raise ValueError("قيمة ليست رقم")
        
    else:
        raise ValueError("الطلب ناقص حقل")
    return order

# ---------- تمرين 5: خط أنابيب صغير — من الرسائل للتكلفة ----------
# اكتب دالة summarize(messages) تاخد list رسائل، وترجع dict فيه:
# {"routine": عدد الروتيني، "complex": عدد المعقّد، "total_cost": تكلفة كل الرسائل}
# استخدم دوال التمرينين 1 و 2 من فوق — ماتعيدش الكود.
def summarize(messages):
    # TODO: نفّذ هنا
    routine = 0
    complex = 0
    total_cost = 0

    # calc the routine and complex
    for message in messages:
        if is_routine(message):
            routine += 1
        else:
            complex += 1
        # Calc The Cost
        total_cost += estimate_cost(message, price_per_1m=0.15)
    return {"routine": routine, "complex": complex, "total_cost": total_cost}

# ---------- اختبارات: ماتعدّلش فيها، هي اللي تحكم صح ولا غلط ----------
if __name__ == "__main__":
    assert abs(estimate_cost(" ".join(["كلمة"] * 100)) - 0.0000195) < 1e-9
    assert estimate_cost("") == 0
    assert is_routine("بكام البيتزا؟") is True
    assert is_routine("عندي ألم غريب، أعمل إيه؟") is False
    assert answer_from_sheet("عايز أعرف سعر البرجر") == 95
    assert answer_from_sheet("عندكم سوشي؟") is None
    assert clean_order({"name": "  محمد ", "item": "بيتزا", "qty": "2"}) == {
        "name": "محمد", "item": "بيتزا", "qty": 2}
    try:
        clean_order({"name": "أحمد", "item": "برجر"})
        raise AssertionError("كان لازم ValueError لحقل ناقص")
    except ValueError:
        pass
    result = summarize(["بكام الشاورما؟", "مواعيد العيادة إمتى؟", "عندي شكوى من الخدمة"])
    assert result["routine"] == 2 and result["complex"] == 1
    assert result["total_cost"] > 0
    print("كل التمارين صح — م2 خلصت، دوس Complete على هدف م2")
