"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Chuẩn hóa mã khách trên list mới để không sửa buyers; giữ cách đếm bằng count() -> O(n^2) thời gian, O(n) bộ nhớ phụ.
    cleaned = [b.strip().upper() for b in buyers]
    result = []
    for code in cleaned:
        if code not in result and cleaned.count(code) >= min_orders:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    # Chuẩn hóa rồi sắp xếp để gom các mã giống nhau đứng cạnh nhau -> O(n log n) thời gian, O(n) bộ nhớ phụ.
    if not buyers:
        return []
    cleaned = [b.strip().upper() for b in buyers]
    cleaned.sort()

    result = []
    current_code = cleaned[0]
    run_count = 1
    for i in range(1, len(cleaned)):
        if cleaned[i] == current_code:
            run_count += 1
        else:
            if run_count >= min_orders:
                result.append(current_code)
            current_code = cleaned[i]
            run_count = 1
    if run_count >= min_orders:
        result.append(current_code)
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01"], 2),
        (["kh01 ", "KH01", " kh01"], 2),
        (["kh02 ", "kh02 ", "kh02 "], 2),
        (["KH09", "KH09", "KH02", "KH02"], 1),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        ([" kh05 ", "KH01"], 1),
    ]
    for idx, (sample_buyers, threshold) in enumerate(test_cases, start=1):
        res_slow = loyal_customers(sample_buyers, threshold)
        res_fast = loyal_customers_fast(sample_buyers, threshold)
        print(f"Bộ {idx} (min={threshold}): {sample_buyers} -> hàm 1: {res_slow} | hàm 2: {res_fast}")
