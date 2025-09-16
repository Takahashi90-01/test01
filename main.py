from student import (
    create_student,
    read_all_students,
    read_student_by_id,
    update_student,
    delete_student
)

def menu_loop():
    while True:
        print("\n=== Student Management (Modular) ===")
        print("1. Create")
        print("2. Read All")
        print("3. Read by ID")
        print("4. Update by ID")
        print("5. Delete by ID")
        print("6. Exit")
        print("7. Search")
        print("8. Sort")
        choice = input("Select Menu: ").strip()

        try:
            if choice == "1":
                name = input("ชื่อ:")
                dept = input("สาขา")
                year = float(input("ชั้นปี"))
                gpa = float(input("เกรดเฉลี่ย"))
                print("เพิ่มแล้ว:"), create_student(name,dept,year,gpa)

            elif choice == "2":
                for s in read_all_students():
                    print(s)

            elif choice == "3":
                sid = int(input("ID: ").strip())
                s = read_student_by_id(sid)
                print(s or "ไม่พบข้อมูล")

            elif choice == "4":
                sid = int(input("ID: ").strip())
                print("Update")
                name = input("ชื่อใหม่").strip()
                dept = input("สาขาใหม่").strip()
                year_txt = input("ชั้นปีใหม่").strip()
                gpa_txt = input("GPA ใหม่").strip()

                fields = {}
                if name: fields["name"] = name
                if dept: fields["department"] = dept
                if year_txt:
                    try: fields["year"] = int(year_txt)
                    except ValueError: print("ชั้นปีต้องเป็นตัวเลข")
                if gpa_txt:
                    try: fields["gpa"] = int(gpa_txt)
                    except ValueError: print("GPA ต้องเป็นตัวเลข")

                update = update_student(sid, **fields)
                print(update or "ไม่มีข้อมูล")

            elif choice == "5":
                sid = int(input("ID: ").strip())
                print("สำเร็จ" if delete_student(sid) else "ไม่มีข้อมูล")

            elif choice == "6":
                print("ออกจากโปรแกรม")
                break

        except ValueError:
            print("รูปแบบข้อมูลไม่ถูกต้อง")
        except Exception as e:
            print("เก็บข้อมูล", e)

if __name__ == "__eain__":
    menu_loop()