while True:

    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát")

    lua_chon = int(input("Chọn chức năng: "))

    if lua_chon == 1:
        so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))

        chi_nhanh_max = 0
        tong_max = 0

        co_lop_duoi_10 = False

        for chi_nhanh in range(1,so_chi_nhanh + 1):

            tong_hoc_vien = 0

            so_lop = int(input("Nhập số lớp chi nhánh "+ str(chi_nhanh)+ ": "))

            for lop in range(1,so_lop + 1):

                while True:

                    so_hoc_vien = int(input("Lớp "+ str(lop)+ ": "))

                    if so_hoc_vien < 0:

                        print("Số học viên không hợp lệ")

                    else:
                        break

                tong_hoc_vien += so_hoc_vien

                if so_hoc_vien < 10:

                    co_lop_duoi_10 = True

                    print("Chi nhánh",chi_nhanh,"- Lớp",lop,  "dưới 10 học viên")

            print("Tổng học viên chi nhánh",chi_nhanh,":",tong_hoc_vien)

            if tong_hoc_vien > tong_max:

                tong_max = tong_hoc_vien

                chi_nhanh_max = chi_nhanh

        print("Chi nhánh đông học viên nhất:",chi_nhanh_max)

        if not co_lop_duoi_10:

            print("Không có lớp nào dưới 10 học viên")

    elif lua_chon == 2:

        print("Nhập số chi nhánh,"" số lớp và số học viên.")

        print("Hệ thống thống kê tự động.")

    elif lua_chon == 3:

        print("Thoát chương trình")

        break

    else:

        print("Lựa chọn không hợp lệ")