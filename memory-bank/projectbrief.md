# Project Brief: PyCharmMiscProject

## Tổng quan dự án
Dự án Python chứa các công cụ AI và xử lý dữ liệu đa dạng, bao gồm:
- Phân tích và tạo nội dung mạng xã hội từ bài viết
- Trích xuất thông tin từ văn bản
- Phân tích hình ảnh từ URL
- Tích hợp với OpenAI và Google Gemini AI

## Mục tiêu chính
1. Tạo các hàm tiện ích AI để xử lý nội dung
2. Tích hợp nhiều API AI khác nhau
3. Cung cấp các công cụ phân tích dữ liệu
4. Tạo nội dung tự động cho mạng xã hội

## Công nghệ sử dụng
- Python 3.13.6
- OpenAI API (GPT-4.1-mini)
- Google Gemini AI
- BeautifulSoup cho web scraping
- Requests cho HTTP requests
- Pydantic cho data validation

## Cấu trúc hiện tại
- `notebook.ipynb`: Jupyter notebook với hàm tạo nội dung mạng xã hội
- `OpenAPI.py`: Trích xuất thông tin sự kiện từ văn bản
- `googlegenai.py`: Tích hợp Google Gemini AI
- `main.py`: File chính của dự án 