# PyCharmMiscProject - Công cụ AI đa năng

Dự án Python chứa các công cụ AI và xử lý dữ liệu đa dạng, bao gồm phân tích hình ảnh, tạo nội dung mạng xã hội, và trích xuất thông tin.

## 🚀 Tính năng chính

### 1. Phân tích hình ảnh từ URL
- Sử dụng OpenAI Vision API và Google Gemini Vision
- Hỗ trợ nhiều định dạng hình ảnh
- Tùy chỉnh prompt phân tích
- Xử lý lỗi robust

### 2. Tạo nội dung mạng xã hội
- Tự động tạo post từ bài viết online
- Tích hợp web scraping
- Sử dụng AI để tối ưu nội dung

### 3. Trích xuất thông tin
- Parse thông tin từ văn bản
- Tích hợp với Pydantic
- Validation dữ liệu tự động

## 📦 Cài đặt

1. Clone repository:
```bash
git clone <repository-url>
cd PyCharmMiscProject
```

2. Tạo virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# hoặc
.venv\Scripts\activate  # Windows
```

3. Cài đặt dependencies:
```bash
pip install -r requirements.txt
```

## 🔧 Cấu hình API Keys

Đảm bảo bạn có API keys cho:
- OpenAI API
- Google Gemini API

Các keys đã được cấu hình sẵn trong code (chỉ dùng cho demo).

## 📖 Sử dụng

### Phân tích hình ảnh

```python
from image_analyzer import analyze_image_from_url, get_image_info

# Phân tích với OpenAI
result = analyze_image_from_url(
    image_url="https://example.com/image.jpg",
    provider="openai",
    prompt="Mô tả chi tiết hình ảnh này"
)

# Phân tích với cả hai AI
result = analyze_image_from_url(
    image_url="https://example.com/image.jpg",
    provider="both"
)

# Lấy thông tin hình ảnh
info = get_image_info("https://example.com/image.jpg")
```

### Tạo nội dung mạng xã hội

```python
from notebook import generate_social_post

post = generate_social_post("https://example.com/article")
print(post)
```

### Trích xuất thông tin

```python
from OpenAPI import extract_calendar_event

event = extract_calendar_event("Tôi là Phan Quốc Đạt.")
print(event)
```

## 🎯 Demo

Chạy demo phân tích hình ảnh:

```bash
python demo_image_analyzer.py
```

## 📁 Cấu trúc dự án

```
PyCharmMiscProject/
├── image_analyzer.py      # Hàm phân tích hình ảnh
├── demo_image_analyzer.py # Demo phân tích hình ảnh
├── notebook.ipynb        # Jupyter notebook với hàm tạo nội dung
├── OpenAPI.py           # Trích xuất thông tin sự kiện
├── googlegenai.py       # Tích hợp Google Gemini
├── main.py              # File chính
├── requirements.txt     # Dependencies
└── README.md           # Hướng dẫn sử dụng
```

## 🔍 API Reference

### `analyze_image_from_url()`

Phân tích hình ảnh từ URL sử dụng AI.

**Parameters:**
- `image_url` (str): URL của hình ảnh
- `provider` (str): "openai", "gemini", hoặc "both" (mặc định)
- `prompt` (str): Câu hỏi hoặc yêu cầu phân tích

**Returns:**
- Dict chứa kết quả phân tích từ AI

### `get_image_info()`

Lấy thông tin cơ bản về hình ảnh.

**Parameters:**
- `image_url` (str): URL của hình ảnh

**Returns:**
- Dict chứa thông tin hình ảnh (kích thước, định dạng, dung lượng)

## 🛠️ Xử lý lỗi

Hàm phân tích hình ảnh có xử lý lỗi robust:
- URL không hợp lệ
- Hình ảnh không tồn tại
- Lỗi API
- Timeout

## 🤝 Đóng góp

1. Fork repository
2. Tạo feature branch
3. Commit changes
4. Push to branch
5. Tạo Pull Request

## 📄 License

MIT License 