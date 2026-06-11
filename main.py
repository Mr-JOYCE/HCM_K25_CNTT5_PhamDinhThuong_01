def display_staff(staff: list[dict]):
    print('--- DANH SÁCH NHÂN VIÊN ---')
    print('-' * 150)
    print(f"{'Mã NV':<6} | {'Họ tên':<15} | {'Lương ngày':<10} | {'Số ngày công':<15} | {'Phụ cấp':<15} | {'Tổng thu nhập':<15} | {'Phân loại thu nhập'}")
    print('-' * 150)
    for people in staff:
        print(f"{people['Identifier']:<6} | {people['name']:<15} | {people['wage_day']:<10,} | {people['day_work']:<15} | {people['price_allow']:<15,} | {people['total_price']:<15,} | {people['classify']}")
        print('-' * 150)

def add_staff(staff: list[dict]):
    id = input('Nhập mã nhân viên mới: ').strip().upper()
    name = input('Nhập tên nhân viên mới: ').strip().title()
    wage_day = int(input('Nhâp lương ngày: '))
    day_work = int(input('Nhập số ngày công: '))
    price_allow = int(input('Nhập phụ cấp: '))

    total_price = (wage_day * day_work) + price_allow

    if total_price > 30_000_000:
        classify = 'Cao'
    elif total_price > 15_000_000:
        classify = 'Khá'
    elif total_price > 9_000_000:
        classify = 'Trung bình'
    else:
        classify = 'Thấp'

    staff.append(
        {
            'Identifier': id,
            'name': name,
            'wage_day': wage_day,
            'day_work': day_work,
            'price_allow': price_allow,
            'total_price': total_price,
            'classify': classify
        }
    )
    print('Thêm nhân viên mới thành công!')

def update_staff(staff: list[dict]):
    id = input('Nhập mã nhân viên muốn cập nhật: ').strip().upper()

    for people in staff:
        if people['Identifier'] == id:
            wage_day = int(input('Nhâp lương ngày mới: '))
            day_work = int(input('Nhập số ngày công mới: '))
            price_allow = int(input('Nhập phụ cấp mới: '))
            
            total_price = (wage_day * day_work) + price_allow
            
            if total_price > 30_000_000:
                classify = 'Cao'
            elif total_price > 15_000_000:
                classify = 'Khá'
            elif total_price > 9_000_000:
                classify = 'Trung bình'
            else:
                classify = 'Thấp'

            people['wage_day'] = wage_day
            people['day_work'] = day_work
            people['price_allow'] = price_allow
            people['total_price'] = total_price
            people['classify'] = classify
            print(f"Đã cập nhật nhân viên với Mã NV: {id} THÀNH CÔNG")
            return

    print(f"Không tìm tháy nhân viên với mã {id}")
    
def del_staff(staff: list[dict]):
    id = input('Nhập mã nhân viên muốn xóa: ').strip().upper()

    for i,people in enumerate(staff, 0):
        if people['Identifier'] == id:
            staff.pop(i)
            print(f'Đã xóa nhân viên với mã {id}')
            return
    print(f"Không tìm tháy nhân viên với mã {id}")

def find_staff(staff: list[dict]):
    print('1. Tìm kiếm theo Mã NV: ')
    print('2. Tìm kiếm theo tên NV: ')
    option = int(input('Nhập lựa chọn của bạn: '))

    if option == 1:
        id = input('Nhập mã nhân viên muốn tìm: ').strip().upper()
        for people in staff:
            if people['Identifier'] == id:
                print(f"{people['Identifier']:<6} | {people['name']:<15} | {people['wage_day']:<10,} | {people['day_work']:<15} | {people['price_allow']:<15,} | {people['total_price']:<15,} | {people['classify']}")
                return

    if option == 2:
        name = input('Nhập tên nhân viên muốn tìm').strip().title()
        for people in staff:
            if people['name'] == name:
                print(f"{people['Identifier']:<6} | {people['name']:<15} | {people['wage_day']:<10,} | {people['day_work']:<15} | {people['price_allow']:<15,} | {people['total_price']:<15,} | {people['classify']}")
                return

    print('Không tìm thấy nhân viên!')
        

def main():
    Staff = [
        {
            'Identifier': 'NV001',
            'name': "Nguyen Van A",
            'wage_day': 400_000,
            'day_work': 25,
            'price_allow': 1_500_000,
            'total_price': 11_500_000,
            'classify': 'Khá'
        }
    ]

    while True:
        print('-' * 40)
        print('QUẢN LÍ NHÂN VIÊN'.center(40))
        print('-' * 40)
        print('1. Hiển thị danh sách nhân viên')
        print('2. Tiếp nhận nhân viên mới')
        print('3. Cập nhật thông tin và ngày công')
        print('4. Xóa nhân viên')
        print('5. Tìm kiếm nhân viên')
        print('6. Thống kê quỹ lương và nhân sự')
        print('7. Phân loại và thu nhập tự động')
        print('8. Thoát chương trình')
        print('-' * 40)

        try:
            choice = int(input('Nhập lựa chọn của bạn (1 -> 8): '))

            if choice not in range(1, 9):
                print("Lựa chọn không hợp lệ. Vui lòng nhập (1 -> 8)")
                continue
        except:
            print('Bạn nhập không phải là số. Vui lòng nhập lại')
            continue

        match choice:
            case 1:
                display_staff(Staff)

            case 2:
                add_staff(Staff)

            case 3:
                update_staff(Staff)

            case 4:
                del_staff(Staff)

            case 5:
                find_staff(Staff)

            case 8:
                print('Cảm ơn bạn đã sử dụng chương trình!!')
                break

            case _:
                print('Lựa chọn không hợp lệ vui lòng nhập lại!!')


if __name__ == "__main__":
    main()