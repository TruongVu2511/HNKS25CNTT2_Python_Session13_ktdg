employee_list = []
while True :
    print("""
          =======================================================
                    QUẢN LÝ NHÂN SỰ - STAFF MANAGER
          =======================================================
                1. Thêm nhân viên mới
                2. Danh sách nhân viên
                3. Tìm kiếm nhân viên ( theo mã)
                4. Xóa nhân viên khỏi hệ thống
                5. Thoát chương trình
          =======================================================                
          """)
    choice = int(input("Mời bạn nhập lựa chọn (1-5) : "))
    match choice :  
        case 2:
            if employee_list == [] :
                print("Chưa có dữ liệu nhân sự!")
            else : 
                for employee in employee_list :
                    print(f"""
                        ID               | TÊN NHÂN VIÊN         | MỨC LƯƠNG
                        ---------------------------------------------------
                        {employee["id"]} | {employee["name"]}    | {employee["salary"]}
                        
                        """)
        case 3:
            input_id = int(input("Nhập id của nhân viên cần tìm : "))
            flag = False 
            for id_search in employee_list :
                if input_id == id_search["id"] :
                    print(f"id : {id_search["id"]}, name : {id_search["name"]}, salary : {id_search["salary"]}")
                    flag = True
            if flag == False :
                print(f"Không tìm thấy nhân viên có ID {input_id}")
        case 4:
            delete_id = int(input("Nhập id của nhân viên cần xóa : "))
            flag = False 
            for delete in employee_list :
                if delete_id == delete["id"] :
                    employee_list.pop(delete_id - 101)
                    print(f"Đã xóa nhân viên ID {delete_id} thành công! ")
            if flag == False :
                print("Không tìm thấy nhân viên để xóa!")
        case 5:
            print("Thoát chương trình!")
            break