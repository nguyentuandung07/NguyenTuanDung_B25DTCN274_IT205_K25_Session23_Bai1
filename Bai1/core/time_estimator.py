import datetime

def predict_eta(departure_str, distance_km, speed=60):
    """Tính toán thời gian đến dự kiến (ETA) dựa trên vận tốc và khoảng cách."""
    dep_time = datetime.datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")
    hours_needed = distance_km / speed
    
    # Sử dụng timedelta để cộng thời gian chuẩn xác
    eta = dep_time + datetime.timedelta(hours=hours_needed)
    return eta