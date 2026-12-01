"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết (đã sửa)."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa sang list mới (không sửa list đầu vào); dùng count() nên thời gian O(n^2), bộ nhớ phụ O(n)
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for code in normalized:
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai: chuẩn hóa và sắp xếp rồi đếm nhóm liên tiếp, thời gian O(n log n), bộ nhớ phụ O(n)."""
    if not buyers:
        return []
    # Sắp xếp bản sao đã chuẩn hóa: O(n log n) thời gian, O(n) bộ nhớ phụ, không sửa list gốc
    normalized = sorted(b.strip().upper() for b in buyers)
    result = []
    current = normalized[0]
    count = 1
    # Duyệt 1 lượt để đếm các mã giống nhau đứng cạnh nhau -> O(n)
    for i in range(1, len(normalized)):
        if normalized[i] == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = normalized[i]
            count = 1
    if count >= min_orders:
        result.append(current)
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
        (["KH01", "KH02", "KH01"], 2),
        (["KH03", "kh03 ", " KH03"], 2),
        (["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH01", "KH01", "kh01 "], 1),
        (["KH05", "KH02"], 1),
    ]
    for idx, (buyers, min_orders) in enumerate(test_cases, start=1):
        res1 = loyal_customers(buyers, min_orders)
        res2 = loyal_customers_fast(buyers, min_orders)
        print(f"Bộ {idx}: loyal_customers={res1} | loyal_customers_fast={res2}")
