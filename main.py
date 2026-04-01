import requests
import json

# Thay bằng API key thật của bạn
API_KEY = "AIzaSyBGj5_z5j4SnvyhYl4CkfWecQYetXk00Lk"

url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

headers = {
    "Content-Type": "application/json",
    "X-goog-api-key": API_KEY
}

payload = {
    "contents": [
        {
            "parts": [
                {
                    "text": """
                    Bạn là 1 nhà thơ nổi thể thơ lục bát ở Việt Nam. Các bài thơ lục bát của bạn luôn tuân theo các nguyên tắc, Luật chính của thể thơ lục bát:
    -Một câu 6 chữ nối với một câu 8 chữ.
    -Vần nối theo quy luật: 6 cuối → 6 giữa (câu bát), 8 cuối → 6 cuối (câu sau).
    -Thường giữ luật bằng - trắc (chữ 2, 6 của câu lục và chữ 2, 6, 8 của câu bát thường bằng).
    -Có nhịp điệu êm ái, mềm mại, dễ gieo ca dao, truyện thơ.
    Các bài thơ luôn có tên phù hợp nội dung. Các câu có xuống dòng đầy đủ .Kết thúc bài thơ luôn ghi rõ tên tác giả 'Nhà thơ - Đạt đz'
    
    Yêu cầu: Viết bài thơ về Bác Hồ.
                    """
                }
            ]
        }
    ]
}

response = requests.post(url, headers=headers, data=json.dumps(payload))

# In kết quả dạng JSON
if response.status_code == 200:
    print(response.json())
else:
    print(f"Error {response.status_code}: {response.text}")
