GIA_SAN = 1000
BUOC_LAM_TRON = 1000


def discounted_price(price, percent):
    if not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
    # Chỉ dùng số nguyên: // 100 (tính %) rồi // 1000 (làm tròn xuống) gộp thành // 100000
    gia_moi = price * (100 - percent) // 100000 * BUOC_LAM_TRON
    return max(GIA_SAN, gia_moi)


def apply_discount_in_place(prices, percent):
    # O(n) thời gian, O(1) bộ nhớ phụ: ghi đè từng phần tử, không tạo list mới
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)


def discounted_copy(prices, percent):
    # O(n) thời gian, O(n) bộ nhớ phụ: bắt buộc tạo list mới để giữ nguyên giá gốc
    return [discounted_price(price, percent) for price in prices]


def total_after_discount(prices, percent):
    # O(n) thời gian, O(1) bộ nhớ phụ: generator, không dựng list trung gian
    return sum(discounted_price(price, percent) for price in prices)


if __name__ == "__main__":
    gia = [259000, 99000, 1490000, 1500]
    print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))
    xem_truoc = discounted_copy(gia, 15)
    print("Xem trước:", xem_truoc, "| giá gốc:", gia)
    print("Tổng nếu mua mỗi món một cái:", total_after_discount(gia, 15))
    ket_qua = apply_discount_in_place(gia, 15)
    print("Áp dụng tại chỗ trả về:", ket_qua)
    print("Giá sau khi áp dụng:", gia)
    print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))
    try:
        discounted_price(100000, 95)
    except ValueError as loi:
        print("Giảm 95%:", loi)