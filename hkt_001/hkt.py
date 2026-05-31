players = {
    "ma_ct": "CR7",
    "ten_ct": "Ronaldo",
    "so_tran": 20,
    "ban_thang": 15,
    "kien_tao": 5,
    "diem_thanh_tich": 35,
    "danh_hieu": "Bạc"
}

while True:
    print("\n===== QUẢN LÝ CẦU THỦ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Thống kê số lượng cầu thủ theo danh hiệu")
    print("9. Hiển thị danh sách cầu thủ có nhiều danh hiệu và ít danh hiệu nhất")
    print("10. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:

        case "1":
            if len(players) == 0:
                print("Danh sách trống!")
            else:
                for player in players:
                    print(player)

        case "2":
            ma_ct = input("Nhập mã cầu thủ: ")

            ton_tai = False

            for player in players:
                if player["ma_ct"] == ma_ct:
                    ton_tai = True

            if ton_tai:
                print("Mã cầu thủ đã tồn tại!")
            else:
                ten_ct = input("Nhập tên cầu thủ: ")
                so_tran = int(input("Nhập số trận: "))
                ban_thang = int(input("Nhập bàn thắng: "))
                kien_tao = int(input("Nhập kiến tạo: "))

                if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
                    print("Dữ liệu không hợp lệ!")
                else:
                    diem = ban_thang * 2 + kien_tao

                    if diem > 40:
                        danh_hieu = "Vàng"
                    elif diem > 20:
                        danh_hieu = "Bạc"
                    else:
                        danh_hieu = "Đồng"

                    player = {
                        "ma_ct": ma_ct,
                        "ten_ct": ten_ct,
                        "so_tran": so_tran,
                        "ban_thang": ban_thang,
                        "kien_tao": kien_tao,
                        "diem_thanh_tich": diem,
                        "danh_hieu": danh_hieu
                    }

                    players.append(player)

                    print("Thêm thành công!")

        case "3":
            ma_ct = input("Nhập mã cầu thủ cần cập nhật: ")

            found = False

            for player in players:
                if player["ma_ct"] == ma_ct:
                    found = True

                    ban_thang = int(input("Nhập bàn thắng mới: "))
                    kien_tao = int(input("Nhập kiến tạo mới: "))

                    player["ban_thang"] = ban_thang
                    player["kien_tao"] = kien_tao

                    diem = ban_thang * 2 + kien_tao
                    player["diem_thanh_tich"] = diem

                    if diem > 40:
                        player["danh_hieu"] = "Vàng"
                    elif diem > 20:
                        player["danh_hieu"] = "Bạc"
                    else:
                        player["danh_hieu"] = "Đồng"

                    print("Cập nhật thành công!")

            if found == False:
                print("Không tìm thấy cầu thủ!")

        case "4":
            ma_ct = input("Nhập mã cầu thủ cần xóa: ")

            found = False

            for player in players:
                if player["ma_ct"] == ma_ct:
                    found = True

                    xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")

                    if xac_nhan == "y":
                        players.remove(player)
                        print("Đã xóa thành công!")

            if found == False:
                print("Không tìm thấy cầu thủ!")

        case "5":
            keyword = input("Nhập mã hoặc tên cầu thủ: ")

            found = False

            for player in players:
                if keyword.lower() in player["ma_ct"].lower() or keyword.lower() in player["ten_ct"].lower():
                    print(player)
                    found = True

            if found == False:
                print("Không tìm thấy cầu thủ!")

        case "6":
            print("1. Theo điểm thành tích giảm dần")
            print("2. Theo bàn thắng giảm dần")

            lua_chon = input("Chọn: ")

            if lua_chon == "1":

                for i in range(len(players)):
                    for j in range(i + 1, len(players)):
                        if players[i]["diem_thanh_tich"] < players[j]["diem_thanh_tich"]:
                            temp = players[i]
                            players[i] = players[j]
                            players[j] = temp

                print("Đã sắp xếp!")

            elif lua_chon == "2":

                for i in range(len(players)):
                    for j in range(i + 1, len(players)):
                        if players[i]["ban_thang"] < players[j]["ban_thang"]:
                            temp = players[i]
                            players[i] = players[j]
                            players[j] = temp

                print("Đã sắp xếp!")

        case "7":
            vang = 0
            bac = 0
            dong = 0

            for player in players:
                if player["danh_hieu"] == "Vàng":
                    vang += 1
                elif player["danh_hieu"] == "Bạc":
                    bac += 1
                else:
                    dong += 1

            print("Số cầu thủ đạt Vàng:", vang)
            print("Số cầu thủ đạt Bạc:", bac)
            print("Số cầu thủ đạt Đồng:", dong)

        case "8":
            vang = 0
            bac = 0
            dong = 0

            for player in players:
                if player["danh_hieu"] == "Vàng":
                    vang += 1
                elif player["danh_hieu"] == "Bạc":
                    bac += 1
                else:
                    dong += 1

            print("Vàng:", vang)
            print("Bạc:", bac)
            print("Đồng:", dong)
        case "9":
            if len(players) == 0:
                print("Danh sách trống!")
            else:
                print("\nDanh sách cầu thủ đạt danh hiệu Vàng:")
            for player in players:
                if player["danh_hieu"] == "Vàng":
                    print(player["ma_ct"], "-", player["ten_ct"])

                print("\nDanh sách cầu thủ đạt danh hiệu Đồng:")
            for player in players:
                if player["danh_hieu"] == "Đồng":
                    print(player["ma_ct"], "-", player["ten_ct"])

        case "10":
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")