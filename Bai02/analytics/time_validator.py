from datetime import datetime

def parse_and_inspect_date(date_str):
    """
    Kiểm tra ngày upload.
    Trả về datetime nếu hợp lệ.
    Trả về None nếu lỗi.
    """

    try:
        return datetime.strptime(date_str, "%Y-%m-%d")

    except ValueError:
        print(
            f"[WARNING] Định dạng ngày upload '{date_str}' không tồn tại"
        )
        return None