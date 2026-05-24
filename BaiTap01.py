branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

# Duyệt theo từng chi nhánh trước
for branch in range(1, branch_count + 1):

    # Trong mỗi chi nhánh, duyệt từng tháng
    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        print(
            f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng"
        )