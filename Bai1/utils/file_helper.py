import os

def create_log_dir(dir_name):
    """Kiểm tra và tạo thư mục lưu log an toàn."""
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
        return True
    return False