import mysql.connector

class Database():

    def __init__(self):
        self.my_connection=mysql.connector.connect(host="localhost", user="root", password="" #=> Enter your MySQL password here
        )
        self.my_cursor=self.my_connection.cursor()
        self.my_cursor.execute("CREATE DATABASE IF NOT EXISTS phonebook_db")
        self.my_cursor.execute("USE phonebook_db")
        self.my_cursor.execute("""CREATE TABLE IF NOT EXISTS contacts (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL,
                               phone VARCHAR(11) NOT NULL, email VARCHAR(100), address TEXT)""")
        self.my_connection.commit()

    # این‌ها ANSI escape codes هستن؛ کدهایی که وقتی داخل رشتهٔ پرینت قرار می‌گیرن، رنگ و استایل متن ترمینال رو تغییر می‌دهند
    RED="\033[91m"
    GREEN="\033[92m"
    YELLOW="\033[93m"
    RESET="\033[0m"

    def validate_phone(self, phone):
        if len(phone)==11 and phone.startswith('09') and phone.isdigit():
            return True
        else:
            print(f"{self.RED} خطا: شماره تلفن نامعتبر است! باید 11 رقم و با 09 شروع شود. {self.RESET}")
            return False

    def validate_email(self, email):
        if '@' in email and email.count('@')==1:
            return True
        else:
            print(f"{self.RED} خطا: ایمیل نامعتبر است! باید شامل @ باشد. {self.RESET}")
        return False

    def validate_name(self, name):
        if name.strip():
            return True
        else:
            print(f"{self.RED} خطا: نام نمی‌تواند خالی باشد. {self.RESET}")
        return False

    def add_contact(self, name, phone, email, address=""):
        name_ok=self.validate_name(name)
        phone_ok=self.validate_phone(phone)
        email_ok=self.validate_email(email)

        if name_ok and phone_ok and email_ok:
            self.my_cursor.execute("INSERT INTO contacts (name, phone, email, address) VALUES (%s, %s, %s, %s)",
                           (name, phone, email, address))
            self.my_connection.commit()
            print(f"{self.GREEN} مخاطب با موفقیت اضافه شد! {self.RESET}")

    def show_all_contacts(self):
        self.my_cursor.execute("SELECT * FROM contacts")
        results=self.my_cursor.fetchall() # لیستی از تاپل ها

        if not results: # اگر لیست خالی باشد (یعنی هیچ مخاطبی در دیتابیس نیست)
            print(self.YELLOW + " هیچ مخاطبی ثبت نشده است." + self.RESET)
            return

        for row in results:
            print(f"\nID: {row[0]}")
            print(f"نام: {row[1]}")
            print(f"تلفن: {row[2]}")
            print(f"ایمیل: {row[3]}")
            print(f"آدرس: {row[4]}")
            print("-" * 20)

    def search_contact(self, name):
        self.my_cursor.execute("SELECT * FROM contacts WHERE name LIKE %s", (f"%{name}%",))
        results=self.my_cursor.fetchall()

        if not results:
            print(self.RED + " مخاطب پیدا نشد." + self.RESET)
            return

        print(self.GREEN + f" نتایج جستجو برای «{name}»: " + self.RESET)

        for row in results:
            print(f"\nID: {row[0]}")
            print(f"نام: {row[1]}")
            print(f"تلفن: {row[2]}")
            print(f"ایمیل: {row[3]}")
            print(f"آدرس: {row[4]}")
            print("-" * 20)

    def main_program(self):
        while True:
            print("\n=== سیستم مدیریت دفترچه تلفن ===")
            print("۱. افزودن مخاطب")
            print("۲. نمایش تمام مخاطبین")
            print("۳. جستجوی مخاطب")
            print("۴. خروج")

            choice=input("انتخاب شما: ")
            match choice:
                case "1":
                    while True:
                        name=input("نام: ")
                        if self.validate_name(name):
                            break
                    while True:
                        phone=input("شماره تلفن: ")
                        if self.validate_phone(phone):
                            break
                    while True:
                        email=input("ایمیل: ")
                        if self.validate_email(email):
                            break
                    address=input("آدرس: ")
                    self.add_contact(name, phone, email, address)

                case "2":
                    self.show_all_contacts()

                case "3":
                    search_name=input("نام مورد جستجو: ")
                    self.search_contact(search_name)

                case "4":
                    print("خروج از برنامه")
                    break

                case _:
                    print("گزینه نامعتبر!")

my_db=Database()
my_db.main_program()