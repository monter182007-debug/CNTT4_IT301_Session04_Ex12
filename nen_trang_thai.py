"""Tóm tắt chuỗi trạng thái giao dịch tự động (nạp tiền điện thoại định kỳ) trên ví MoMo."""


def clean(status):
    """Có sẵn. Chuẩn hóa trạng thái: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return status.strip().upper()


def compress(statuses):
    """List các cặp (trạng thái đã chuẩn hóa, số lần liên tiếp), ví dụ ["OK", "ok", "FAIL"] thành [("OK", 2), ("FAIL", 1)]."""
    # Trường hợp cơ sở
    if not statuses:
        return []

    #Lấy ra phần nén và phần đầu
    current_status = clean(statuses[0])
    rest_compressed = compress(statuses[1:])

    # Tạo 1 list mới ko làm thay đổi phần nén rest_compressed
    if not rest_compressed:
        return [(current_status,1)]

    first_status, first_count = rest_compressed[0]

    if first_status == current_status:
        return [(current_status,first_count +1)] + rest_compressed[1:]
    return [(current_status,1)] + rest_compressed

def longest_fail_streak(statuses):
    """Số lần FAIL liên tiếp dài nhất; không có FAIL trả về 0."""
    max_streak = 0
    for status ,count in compress(statuses):
        if status =="FAIL" and count > max_streak:
            max_streak = count
    return max_streak


def summary(statuses):
    """Dòng tóm tắt cho người dùng, ví dụ "OK x2, FAIL x1"; list rỗng trả về "Chưa có giao dịch"."""
    if not statuses:
        return "Chưa có giao dịch"

    groups = compress(statuses)
    parts = [f"{status} x{count}" for status, count in groups]
    result = ", ".join(parts)

    if longest_fail_streak(statuses) >= 3:
        result += " | Cảnh báo: 3 lần thất bại liên tiếp"

    return result


if __name__ == "__main__":
    print(summary(["OK", "OK", "FAIL", "OK"]))
    print(summary(["ok ", " OK", "Ok"]))
    print(summary(["OK", "FAIL", "fail", "FAIL ", "OK", "FAIL"]))
    print(summary(["PENDING"]))
    print(summary([]))
    print("FAIL dài nhất:", longest_fail_streak(["FAIL", "OK", "FAIL", "FAIL"]))
