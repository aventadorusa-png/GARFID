# ماشین حساب ساده پایتون
# این برنامه یک ماشین حساب ساده است که عملیات اصلی ریاضی را انجام می‌دهد

def calculate(num1, num2, operator):
    """
    انجام عملیات ریاضی بر اساس عملگر داده شده
    :param num1: عدد اول
    :param num2: عدد دوم
    :param operator: عملگر ریاضی (+, -, *, /)
    :return: نتیجه محاسبه
    """
    if operator == '+':
        # جمع
        return num1 + num2
    elif operator == '-':
        # تفریق
        return num1 - num2
    elif operator == '*':
        # ضرب
        return num1 * num2
    elif operator == '/':
        # تقسیم - بررسی تقسیم بر صفر
        if num2 == 0:
            return "خطا: تقسیم بر صفر امکان‌پذیر نیست!"
        return num1 / num2
    else:
        # عملگر نامعتبر
        return "خطا: عملگر نامعتبر است!"


def main():
    """تابع اصلی برنامه"""
    print("=== ماشین حساب ساده پایتون ===")
    print("عملگرهای پشتیبانی شده: +  -  *  /")
    print()

    try:
        # دریافت عدد اول از کاربر
        num1 = float(input("لطفاً عدد اول را وارد کنید: "))

        # دریافت عملگر از کاربر
        operator = input("لطفاً عملگر را وارد کنید (+, -, *, /): ").strip()

        # دریافت عدد دوم از کاربر
        num2 = float(input("لطفاً عدد دوم را وارد کنید: "))

    except ValueError:
        # مدیریت خطای ورودی نامعتبر
        print("خطا: لطفاً یک عدد معتبر وارد کنید!")
        return

    # محاسبه نتیجه
    result = calculate(num1, num2, operator)

    # نمایش نتیجه
    print()
    print(f"نتیجه: {num1} {operator} {num2} = {result}")


# اجرای برنامه
if __name__ == "__main__":
    main()
