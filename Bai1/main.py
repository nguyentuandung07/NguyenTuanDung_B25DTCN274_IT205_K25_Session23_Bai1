import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

def main():
    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")
    
    # 1. Khởi tạo thư mục log
    create_log_dir("logs")
    print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
    print("---------------------------------------------------------------------------")

    # Dữ liệu đầu vào
    shipments = [
        {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"},
        {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"},
    ]

    # 2. Xử lý từng chuyến xe
    for s in shipments:
        # Tính khoảng cách & ETA
        distance = calculate_distance(s["from_lat"], s["from_lon"], s["to_lat"], s["to_lon"])
        eta = predict_eta(s["depart"], distance)
        
        # Parse deadline để so sánh
        deadline_time = datetime.datetime.strptime(s["deadline"], "%Y-%m-%d %H:%M:%S")

        # Định dạng output
        # (Lưu ý: Kết quả km có thể chênh lệch rất nhỏ tùy vào hằng số Bán kính Trái Đất được sử dụng)
        eta_str = eta.strftime("%Y-%m-%d %H:%M:%S")
        deadline_str = deadline_time.strftime("%H:%M:%S")

        print(f"\n[CHUYẾN XE {s['id']}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {s['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta_str}")

        # 3. Phân tích trạng thái dựa vào ETA và Deadline
        if eta <= deadline_time:
            print(" + Trạng thái: 🟢 AN TOÀN (Kịp tiến độ trước deadline)")
        else:
            print(f" + Trạng thái: 🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_str})")

    print("\n========================================================")

if __name__ == "__main__":
    main()