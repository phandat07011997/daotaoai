from openai import OpenAI
from pydantic import BaseModel

# Cấu hình
OPENAI_API_KEY = ""
OPENAI_MODEL = "gpt-4.1-mini"

# Khởi tạo client
client = OpenAI(api_key=OPENAI_API_KEY)


# Mô hình dữ liệu cho kết quả
class CalendarEvent(BaseModel):
    firstname: str
    lastname: str
    date: str
    participants: list[str]


def extract_calendar_event(text: str) -> CalendarEvent:
    """
    Trích xuất thông tin sự kiện từ văn bản.

    Args:
        text (str): Nội dung chứa thông tin sự kiện.

    Returns:
        CalendarEvent: Thông tin sự kiện được trích xuất.
    """
    try:
        response = client.responses.parse(
            model=OPENAI_MODEL,
            input=[
                {"role": "system", "content": "Tạo thông tin người dùng dạng JSON."},
                {"role": "user", "content": text},
            ],
            text_format=CalendarEvent,
        )
        return response.output_parsed
    except Exception as e:
        raise RuntimeError(f"Lỗi khi gọi API: {e}")


# Ví dụ sử dụng
if __name__ == "__main__":
    event = extract_calendar_event("Tôi là Phan Quốc Đạt.")
    print(event)
