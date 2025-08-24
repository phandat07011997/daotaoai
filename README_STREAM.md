# 🚀 Stream API Interface

Giao diện web để tương tác với API stream của OpenAI thông qua FastAPI.

## Tính năng

- ✅ Giao diện web đẹp mắt và dễ sử dụng
- ✅ Nhập liệu tin nhắn dạng freetext
- ✅ Gửi request đến API `/stream`
- ✅ Hiển thị response stream theo thời gian thực
- ✅ Hỗ trợ tiếng Việt
- ✅ Responsive design

## 🆕 Tính năng mới: Đánh giá CV

- ✅ Upload file CV dạng PDF
- ✅ Nhập thông tin Job Detail
- ✅ Đánh giá độ phù hợp CV với công việc
- ✅ Hiển thị kết quả chi tiết với điểm số và phân tích

## Cài đặt

1. **Cài đặt dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Chạy server:**
   ```bash
   python main1.py
   ```

3. **Truy cập giao diện:**
   - **Trang chủ:** `http://localhost:8000`
   - **Đánh giá CV:** `http://localhost:8000/danhgiacv`

## Cách sử dụng

### Trang chủ (Stream API)
1. **Nhập tin nhắn:** Gõ nội dung tin nhắn vào ô textarea
2. **Gửi tin nhắn:** Nhấn nút "Gửi tin nhắn" hoặc Ctrl+Enter
3. **Xem kết quả:** Response sẽ hiển thị theo thời gian thực dưới dạng stream

### Trang đánh giá CV
1. **Upload CV:** Kéo thả hoặc click để chọn file PDF
2. **Nhập Job Detail:** Gõ mô tả công việc và yêu cầu
3. **Đánh giá:** Nhấn nút "Đánh giá độ phù hợp"
4. **Xem kết quả:** Hiển thị điểm số và phân tích chi tiết

## Cấu trúc dự án

```
├── main1.py                 # FastAPI server với các endpoints
├── stream_interface.html    # Giao diện stream API
├── cv_evaluation.html      # Giao diện đánh giá CV
├── requirements.txt         # Dependencies
└── README_STREAM.md        # Hướng dẫn này
```

## API Endpoints

- `GET /` - Trang chủ với giao diện stream API
- `GET /danhgiacv` - Trang đánh giá CV
- `POST /stream` - API để gửi tin nhắn và nhận response stream
- `POST /cvanalysis` - API để đánh giá CV (đang triển khai)

## Lưu ý

- Đảm bảo API key OpenAI hợp lệ trong `main1.py`
- Server chạy trên port 8000
- CORS được bật để cho phép frontend gọi API
- Giao diện hỗ trợ tiếng Việt hoàn toàn
- API `/cvanalysis` hiện tại trả về thông báo "đang triển khai"

## Troubleshooting

- **Lỗi "Module not found":** Chạy `pip install -r requirements.txt`
- **Port đã được sử dụng:** Thay đổi port trong `main1.py`
- **API key không hợp lệ:** Cập nhật API key OpenAI trong `main1.py`
- **File upload không hoạt động:** Đảm bảo chọn file PDF hợp lệ 