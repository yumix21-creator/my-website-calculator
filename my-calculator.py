def add(a, b):
    """บวก"""
    return a + b

def subtract(a, b):
    """ลบ"""
    return a - b

def multiply(a, b):
    """คูณ"""
    return a * b

def divide(a, b):
    """หาร"""
    if b == 0:
        return "❌ ไม่สามารถหารด้วยศูนย์ได้"
    return a / b

def power(a, b):
    """ยกกำลัง"""
    return a ** b

def modulo(a, b):
    """หารเอาเศษ"""
    if b == 0:
        return "❌ ไม่สามารถหารด้วยศูนย์ได้"
    return a % b


def show_menu():
    print("\n" + "="*40)
    print("       🧮 เครื่องคิดเลข Python")
    print("="*40)
    print("  1. บวก       (+)")
    print("  2. ลบ        (-)")
    print("  3. คูณ       (*)")
    print("  4. หาร       (/)")
    print("  5. ยกกำลัง   (**)")
    print("  6. หารเอาเศษ (%)")
    print("  0. ออกจากโปรแกรม")
    print("="*40)


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("⚠️  กรุณากรอกตัวเลขเท่านั้น!")


def main():
    print("\n✅ ยินดีต้อนรับสู่เครื่องคิดเลข Python!")

    while True:
        show_menu()

        choice = input("\n👉 เลือกการคำนวณ (0-6): ").strip()

        if choice == "0":
            print("\n👋 ขอบคุณที่ใช้งาน! สวัสดี\n")
            break

        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("⚠️  กรุณาเลือก 0-6 เท่านั้น!")
            continue

        a = get_number("📥 กรอกตัวเลขที่ 1: ")
        b = get_number("📥 กรอกตัวเลขที่ 2: ")

        # คำนวณตามที่เลือก
        if choice == "1":
            result = add(a, b)
            symbol = "+"
        elif choice == "2":
            result = subtract(a, b)
            symbol = "-"
        elif choice == "3":
            result = multiply(a, b)
            symbol = "*"
        elif choice == "4":
            result = divide(a, b)
            symbol = "/"
        elif choice == "5":
            result = power(a, b)
            symbol = "**"
        elif choice == "6":
            result = modulo(a, b)
            symbol = "%"

        print("\n" + "-"*40)
        if isinstance(result, str):
            print(f"  {result}")
        else:
            if result == int(result):
                print(f"  📊 {a:g} {symbol} {b:g} = {int(result)}")
            else:
                print(f"  📊 {a:g} {symbol} {b:g} = {result:.4f}")
        print("-"*40)

        input("\n⏎  กด Enter เพื่อคำนวณต่อ...")


# จุดเริ่มต้นโปรแกรม
if __name__ == "__main__":
    main()