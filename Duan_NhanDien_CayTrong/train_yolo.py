# File: train_yolo.py
from ultralytics import YOLO
import os
import torch

def start_training():
    # 1. Kiểm tra phần cứng để ép chạy GPU
    if torch.cuda.is_available():
        selected_device = 0 # Sử dụng card đồ họa số 0
        print(f"🚀 Tìm thấy GPU: {torch.cuda.get_device_name(0)}. Bắt đầu 'nấu' AI...")
    else:
        selected_device = 'cpu'
        print("⚠️ Không tìm thấy GPU NVIDIA, hệ thống sẽ dùng CPU (Chậm).")

    # 2. Xác định đường dẫn Dataset (Lúa và Cà chua)
    # Lấy đường dẫn tuyệt đối của thư mục hiện tại
    base_path = os.getcwd()
    dataset_path = os.path.join(base_path, "data", "dataset_roboflow")

    # 3. Khởi tạo mô hình YOLOv8 phân loại (Classification)
    # Chúng ta dùng bản 'n' (Nano) để tốc độ nhận diện nhanh nhất
    model = YOLO('yolov8n-cls.pt') 

    # 4. Bắt đầu quá trình huấn luyện
    model.train(
        data=dataset_path,   # Đường dẫn tới thư mục ảnh
        epochs=50,           # Học 50 lần để đảm bảo độ chính xác cao
        imgsz=224,           # Kích thước ảnh chuẩn 224x224 (theo Roboflow)
        device=selected_device, # Chạy trên GPU 
        batch=32,            # Xử lý 32 ảnh một lúc (nếu GPU mạnh có thể tăng lên 64)
        workers=8,           # Sử dụng 8 luồng CPU để nạp ảnh cho GPU nhanh hơn
        project='runs/classify', # Thư mục gốc lưu kết quả
        name='nhan_dien_cay_trong_v1', # Tên thư mục cụ thể của lần train này
        exist_ok=True        # Ghi đè nếu đã có thư mục trùng tên
    )

    print("✅ Quá trình huấn luyện hoàn tất!")
    print(f"📍 Kết quả lưu tại: runs/classify/nhan_dien_cay_trong_v1/")

if __name__ == '__main__':
    # Hỗ trợ đa luồng trên Windows
    start_training()