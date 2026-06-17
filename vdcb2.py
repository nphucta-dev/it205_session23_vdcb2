# vì sao import math tất cả lại ga ay ra lỗi anti pattern 
# import toàn bộ hàm vào namespace
# dễ bị trùng tên hàm
# Package cần file gì?
# đánh dấu thư mục là package
# cho phép import module
# có thể khởi tạo package nếu cần
# folder tree:
# RikkeiLogistics
# 
#  main.py
#
#   core
    #   __init__.py
    #  geo_calculator.py
    #  time_estimator.py
# 
#    utils
    #     __init__.py
    #     file_helper.py

import sys
import os
import datetime


from btvn_1.utils.file_helper import create_log_dir
from btvn_1.core.geo_calculator import calculate_distance
from btvn_1.core.time_estimator import predict_eta


shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    }
]


print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS ======")

create_log_dir("logs")

print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
print("-" * 60)

for shipment in shipments:

    distance = calculate_distance(
        shipment["from_lat"],
        shipment["from_lon"],
        shipment["to_lat"],
        shipment["to_lon"]
    )

    eta = predict_eta(
        shipment["depart"],
        distance
    )

    deadline = datetime.datetime.strptime(
        shipment["deadline"],
        "%Y-%m-%d %H:%M:%S"
    )

    print(f"[CHUYẾN XE {shipment['id']}]")
    print(f"+ Khoảng cách vận chuyển: {distance:.2f} km")
    print(f"+ Thời gian khởi hành: {shipment['depart']}")
    print(f"+ Dự kiến cập bến (ETA): {eta}")

    if eta > deadline:
        print(
            f"+ Trạng thái: 🔴 CẢNH BÁO "
            f"(Trễ hạn! Deadline yêu cầu lúc {deadline.strftime('%H:%M:%S')})"
        )
    else:
        print("+ Trạng thái: 🟢 AN TOÀN (Kịp tiến độ trước deadline)")

    print()

print("=" * 60)