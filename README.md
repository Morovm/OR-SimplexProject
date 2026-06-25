# Operations Research — Linear Programming Project

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![PuLP](https://img.shields.io/badge/Solver-PuLP-orange)
![License](https://img.shields.io/badge/License-MIT-green)

پروژه‌ای برای مدل‌سازی و حل یک مسئله بهینه‌سازی خطی (Linear Programming) با استفاده از Python.
هدف، بیشینه‌سازی سود هفتگی یک کارخانه مبلمان با در نظر گرفتن محدودیت‌های منابع تولید است.

---

## شرح مسئله

یک کارخانه مبلمان دو محصول تولید می‌کند: **صندلی** و **میز**.
با توجه به محدودیت‌های موجود در منابع (چوب، نیروی کار، ساعت ماشین)، هدف یافتن ترکیب بهینه تولید برای بیشینه‌سازی سود هفتگی است.

**تابع هدف:**

```
Maximize  Z = 150,000·x1 + 400,000·x2
```

**قیدها:**

```
3x1  + 8x2  ≤ 240   (چوب — کیلوگرم)
2x1  + 4x2  ≤ 100   (نیروی کار — ساعت)
1.5x1 + 3x2 ≤ 80    (ساعت ماشین)
x1, x2 ≥ 0
```

---

## ساختار پروژه

```
├── main.py                      # نقطه ورود — اجرای کامل پروژه
├── solver.py                    # مدل‌سازی و حل مسئله با PuLP
├── visualizer.py                # رسم نمودار ناحیه شدنی با matplotlib
├── requirements.txt             # کتابخانه‌های مورد نیاز
└── output/
    └── feasible_region.png      # نمودار خروجی (auto-generated)
```

---

## نصب و اجرا

```bash
# ۱. Clone کردن پروژه
git clone <repository-url>
cd or_project

# ۲. نصب وابستگی‌ها
pip install -r requirements.txt

# ۳. اجرای پروژه
python main.py
```

---

## خروجی برنامه

```
✅ مسئله حل شد
📊 تعداد صندلی: 0 عدد
🪑 تعداد میز: 25 عدد
💰 سود بهینه: 10,000,000 تومان
```

---

## نتایج بهینه

| متغیر | مقدار |
|---|---|
| تعداد صندلی — x1 | 0 عدد |
| تعداد میز — x2 | 25 عدد |
| سود هفتگی | 10,000,000 تومان |

---

## نمودار ناحیه شدنی

![Feasible Region](output/feasible_region.png)

---

## ابزارها و کتابخانه‌ها

| Library | کاربرد |
|---|---|
| [PuLP](https://coin-or.github.io/pulp/) | مدل‌سازی و حل مسئله LP با الگوریتم Simplex |
| [matplotlib](https://matplotlib.org/) | رسم ناحیه شدنی و نمایش نقطه بهینه |
| [numpy](https://numpy.org/) | محاسبات عددی و یافتن رئوس ناحیه شدنی |
