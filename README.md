# PTIT K24 - AI Integration: Learning Orientation System

## Mô tả
Chương trình được thiết kế cho **Session 02 (Đầu giờ) - Lesson 1: Định hướng học tập đầu môn học** thuộc môn **AI Integration (PTIT K24)**. 

Chương trình cung cấp giải pháp tự động đánh giá tiến độ học tập, quản lý các mô-đun trong lộ trình học tích hợp AI, đồng thời đưa ra các gợi ý/định hướng học tập cá nhân hóa dựa trên kết quả đạt được của sinh viên.

## Cấu trúc bài tập
- `main.py`: Mã nguồn chính chứa các lớp quản lý dữ liệu sinh viên (`StudentProfile`), danh mục bài học (`LearningModule`), và hệ thống đánh giá định hướng (`AIOrientationManager`).
- `orientation_report.json` *(tự động sinh out)*: File báo cáo tiến độ và lời khuyên xuất ra dưới dạng JSON.

## Cách chạy

### Yêu cầu môi trường
- Python >= 3.8 (Không cần cài đặt thư viện ngoài, sử dụng hoàn toàn thư viện chuẩn của Python).

### Lệnh thực thi
Mở terminal tại thư mục chứa file `main.py` và chạy lệnh:

```bash
python main.py
```

## Giải thích Code
1. **`LearningModule` (Dataclass)**: Lưu thông tin chi tiết về từng mô-đun bài học (ID, tên bài, mô tả, trọng số điểm, trạng thái hoàn thành và điểm số).
2. **`StudentProfile` (Dataclass)**: Quản lý thông tin sinh viên và tính toán tiến độ hoàn thành bài học (dựa trên trọng số `%`) cũng như điểm trung bình tích lũy (`GPA`).
3. **`AIOrientationManager`**:
   - `get_default_roadmap()`: Định nghĩa khung chuẩn 5 mô-đun chính của môn AI Integration.
   - `generate_recommendation()`: Hệ thống chuyên gia đơn giản dựa trên quy tắc (Rule-based) để đưa ra định hướng tiếp theo dựa vào `%` hoàn thành.
   - `display_report()`: In báo cáo định dạng đẹp mắt ra terminal.
   - `export_to_json()`: Đóng gói và ghi dữ liệu báo cáo ra file JSON phục vụ tích hợp hệ thống/dashboard sau này.