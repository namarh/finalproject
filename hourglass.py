# مشروع الوحدة الثالثة: الساعة الرملية
def hourglass(n):
    # أ) هرم يشير للأسفل
    for i in range(n, 0, -1):
        for j in range(n - i):
            print(" ", end="")
        for k in range(2 * i - 1):
            print("*", end="")
        print()
    # ب) هرم يشير للأعلى
    for i in range(2, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for k in range(2 * i - 1):
            print("*", end="")
        print()

# المقطع البرمجي الرئيس
size = int(input("أدخل حجم الساعة الرملية: "))
hourglass(size)
