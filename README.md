# Dự đoán nguy cơ mắc bệnh tiểu đường

Đồ án so sánh Linear Regression, KNN và Random Forest trên cùng bộ dữ liệu.

- [PowerPoint](PowerPoint/Du-doan-tieu-duong-3-mo-hinh-Canva-Hoan-chinh.pptx) trình bày lý thuyết, thuật toán và kết quả chạy ba mẫu.
- [Demo](Demo/) chứa ứng dụng Flask, dữ liệu huấn luyện và giao diện dự đoán.

## Chạy demo trên Windows

Từ thư mục này, mở PowerShell và chạy bằng Python 3.10.

```powershell
cd Demo
python -m pip install -r requirements.txt
python app.py
```

Ứng dụng sẽ mở trong trình duyệt. Nếu tab chưa mở, dùng địa chỉ được in trong cửa sổ PowerShell. Bấm **Mẫu A**, **Mẫu B** hoặc **Mẫu C** để xem ba lượt dự đoán. Có thể bấm **Ngẫu nhiên** hoặc tự nhập tám chỉ số rồi bấm **So sánh dự đoán**. Nhấn **Ctrl+C** trong PowerShell để dừng.

Chương trình huấn luyện ba mô hình khi khởi động. Độ chính xác và F1 được tính trên tập kiểm tra. Cột **Dự đoán** cho biết nhãn của hồ sơ đang xem.