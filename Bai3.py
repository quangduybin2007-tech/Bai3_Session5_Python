# ======================================================
# HỆ THỐNG IN SƠ ĐỒ PHÒNG HỌC
# ======================================================

# ======================================================
# NHẬP SỐ LƯỢNG PHÒNG HỌC
# ======================================================

room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))

# ======================================================
# KIỂM TRA EDGE CASE: SỐ PHÒNG KHÔNG HỢP LỆ
# ======================================================

if room_count <= 0:

    print("Số lượng phòng học không hợp lệ")

# ======================================================
# XỬ LÝ DANH SÁCH PHÒNG
# ======================================================

else:

    for room_number in range(1, room_count + 1):

        print(f"\n===== PHÒNG HỌC {room_number} =====")

        # ==============================================
        # NHẬP DỮ LIỆU PHÒNG
        # ==============================================

        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))

        # ==============================================
        # EDGE CASE: DỮ LIỆU <= 0
        # ==============================================

        if row_count <= 0 or seat_count <= 0:

            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")

            continue

        # ==============================================
        # EDGE CASE: PHÒNG QUÁ LỚN
        # ==============================================

        if row_count > 10 or seat_count > 10:

            print("Phòng quá lớn. Dừng nhập dữ liệu")

            break

        # ==============================================
        # IN SƠ ĐỒ PHÒNG HỌC
        # ==============================================

        print("\nSơ đồ chỗ ngồi:\n")

        for row in range(row_count):

            for seat in range(seat_count):

                print("*", end="")

            print()