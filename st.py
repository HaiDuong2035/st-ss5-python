# Input:
#   choice      : int
#   total_branch: int
#   total_class : int
#   stu_in_class: int
# Output:
#   Menu chức năng
#   Tổng số học viên của từng chi nhánh
#   Danh sách lớp có sĩ số dưới 10 học viên
#   Thông báo nếu không có lớp nào dưới 10 học viên
#   Chi nhánh có tổng số học viên cao nhất
#   Hướng dẫn sử dụng chương trình

# while True để chạy menu và nhập lựa chọn
# for branch in range(1, total_branch + 1) để gom nhóm theo chi nhánh và xử lý logic tầm cỡ 1 chi nhánh đơn lẻ
# for cls in range(1, total_class + 1) để gom nhóm theo lớp và xử lý logic tầm cỡ 1 lớp đơn lẻ
# while True để kiểm tra điều kiện của stu_in_class

while True:

    print('===== MENU =====')
    print('1. Nhập dữ liệu và xem báo cáo thống kê')
    print('2. Xem hướng dẫn sử dụng')
    print('3. Thoát chương trình')
    print('================')

    choice = int(input('Nhập lựa chọn: '))

    match choice:

        case 1:

            total_branch = int(input('Nhập số lượng chi nhánh: '))

            highest_total_stu = -1

            branch_highest_stu = -1

            for branch in range(1, total_branch + 1):

                total_class = int(input(f'Nhập số lớp của chi nhánh {branch}: '))
                
                total_stu = 0

                check_cls_less_10 = True

                for cls in range(1, total_class + 1):

                    while True:

                        stu_in_class = int(input(f'Nhập số học viên trong lớp {cls} tại chi nhánh {branch}: '))

                        if stu_in_class >= 0:
                            break

                        print('Số học viên không hợp lệ')

                    total_stu += stu_in_class

                    if stu_in_class < 10:

                        print(f'Lớp {cls} có số học sinh < 10')

                        check_cls_less_10 = False

                print(f'Chi nhánh {branch}:')
                print(f'Tổng số học viên: {total_stu}')

                if check_cls_less_10:

                    print('Không có lớp nào có số học viên dưới 10')

                if total_stu > highest_total_stu:

                    highest_total_stu = total_stu

                    branch_highest_stu = branch

            print(f'Chi nhánh có tổng học viên cao nhất là: {branch_highest_stu}')
        
        case 2:

            print('Nhập vào số chi nhánh, số lớp thuộc chi nhánh đó, số học viên trong lớp')
            print('Nếu số học viên < 0 sẽ yêu cầu nhập lại')
            print('Nếu có lớp có số học viên < 10 => in thông báo tương ứng')
            print('Nếu trong chi nhánh không có lớp nào có số học viên < 10 => in thông báo tương ứng')
            print('Nhau khi nhập xong dữ liệu của 1 chi nhánh sẽ hiển thị tổng số học viên (và thông báo không có lớp nào có số học viên < 10 (nếu có))')
            print('Sau khi nhập hết dữ liệu của tất cả chi nhánh sẽ trả về chi nhánh có tổng học viên cao nhất')

        case 3:

            break

        case _:

            print('Lựa chọn không hợp lệ')