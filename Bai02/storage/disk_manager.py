import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    """
    Tính số block lưu trữ cần sử dụng.
    """
    return math.ceil(size_bytes / block_size)