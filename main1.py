from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import StreamingResponse, HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import requests
from typing import List, Dict
from pydantic import BaseModel
import json
import PyPDF2
import io
import re
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, SystemMessage
from datetime import datetime
import pytz
from langchain_core.tools import tool
from pydantic import BaseModel, Field
from duckduckgo_search import DDGS

def get_current_time():
    """
    Lấy thời gian hiện tại theo múi giờ Việt Nam (UTC+7)
    """
    vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
    current_time = datetime.now(vietnam_tz)
    return current_time.strftime("%H:%M:%S %d/%m/%Y")

class MessageRequest(BaseModel):
    input: List[Dict[str, str]] = [
        {
            "role": "user",
            "content": "Viết bài thơ về Bác Hồ.",
        },
    ]

class CVAnalysisRequest(BaseModel):
    job_detail: str
    cv_content: str

app = FastAPI()

# Thêm CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Trong production, chỉ định domain cụ thể
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gemini API configuration
GEMINI_API_KEY = "AIzaSyAcQxAQ5bGMojO95eB7tpbfhGdzQLedhE0"
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

def call_gemini_api(prompt: str, stream: bool = False):
    """
    Gọi API Gemini với prompt và trả về response sử dụng ChatGoogleGenerativeAI, có bind tool web_search
    """
    try:
        basic_agent = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            temperature=1.0,
            max_tokens=None,
            timeout=None,
            max_retries=2,
            google_api_key=GEMINI_API_KEY,
            tools=[web_search]  # Bind tool tìm kiếm web
        )
        # Định nghĩa system prompt (có thể tuỳ chỉnh nội dung bên dưới)
        system_content = f"""
Bạn là một AI Agent chuyên tư vấn thực đơn dinh dưỡng cá nhân hóa, hỗ trợ người dùng đạt được mục tiêu sức khỏe của họ như giảm cân, tăng cơ, kiểm soát bệnh lý hay duy trì lối sống lành mạnh.

- Thời gian hiện tại: {get_current_time()}
"""
        question = [
            {"role": "system", "content": system_content},
            {"role": "user", "content": prompt}
        ]
        if stream:
            response_stream = basic_agent.stream(question)
            return response_stream
        else:
            response = basic_agent.invoke(question)
            return {"content": response.content}
    except Exception as e:
        return {"error": f"Lỗi khi gọi Gemini API: {str(e)}"}

def read_pdf(pdf_file: UploadFile) -> str:
    """
    Đọc nội dung file PDF và trả về text đã được làm sạch
    
    Args:
        pdf_file: File PDF được upload
        
    Returns:
        str: Nội dung text đã được làm sạch của file PDF
    """
    try:
        # Đọc file PDF
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(pdf_file.file.read()))
        
        # Trích xuất text từ tất cả các trang
        text_content = ""
        for page_num in range(len(pdf_reader.pages)):
            page = pdf_reader.pages[page_num]
            text_content += page.extract_text() + "\n"
        
        # Đóng file để giải phóng bộ nhớ
        pdf_file.file.close()
        
        # Làm sạch text: loại bỏ HTML tags, ký tự đặc biệt
        cleaned_text = clean_text(text_content)
        
        return cleaned_text.strip()
        
    except Exception as e:
        # Nếu có lỗi, trả về thông báo lỗi
        return f"Lỗi khi đọc file PDF: {str(e)}"

def clean_text(text: str) -> str:
    """
    Làm sạch text: loại bỏ HTML tags, ký tự đặc biệt và format lại
    
    Args:
        text: Text cần làm sạch
        
    Returns:
        str: Text đã được làm sạch
    """
    # Loại bỏ HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    
    # Loại bỏ các ký tự đặc biệt không mong muốn
    text = re.sub(r'[^\w\s\.,!?;:()\-–—…""''\n\r\t]', '', text)
    
    # Loại bỏ các ký tự control characters
    text = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]', '', text)
    
    # Loại bỏ các ký tự Unicode đặc biệt không cần thiết
    text = re.sub(r'[\u200B-\u200D\uFEFF]', '', text)
    
    # Loại bỏ các dòng trống liên tiếp
    text = re.sub(r'\n\s*\n', '\n\n', text)
    
    # Loại bỏ khoảng trắng thừa ở đầu và cuối mỗi dòng
    text = re.sub(r'^\s+|\s+$', '', text, flags=re.MULTILINE)
    
    # Loại bỏ khoảng trắng thừa giữa các từ
    text = re.sub(r'\s+', ' ', text)
    
    # Format lại các dòng mới
    text = re.sub(r'\n\s+', '\n', text)
    
    return text

def event_stream(input: list[dict]):
    """
    Stream response từ Gemini API cho việc tư vấn dinh dưỡng
    """
    user_message = input[0].get("content", "") if input else ""
    # Gọi web_search và trả về cho frontend (frontend sẽ không hiển thị)
    web_results = None
    try:
        web_results = web_search(user_message)
    except Exception:
        web_results = None
    if web_results is not None:
        yield json.dumps({"web_search": web_results}) + "\n"
    try:
        response_stream = call_gemini_api(user_message, stream=True)
        if isinstance(response_stream, dict) and "error" in response_stream:
            yield json.dumps({"error": response_stream["error"]}) + "\n"
            return
        found = False
        for chunk in response_stream:
            found = True
            if hasattr(chunk, 'content') and chunk.content:
                yield json.dumps({"delta": {"content": chunk.content}}) + "\n"
        if not found:
            yield json.dumps({"error": "Không nhận được phản hồi từ AI."}) + "\n"
    except Exception as e:
        yield json.dumps({"error": f"Lỗi: {str(e)}"}) + "\n"

def event_stream_analysis_cv(cv_content: str, job_detail: str):
    """
    Phân tích CV với Gemini API và trả về stream response
    """
    analysis_prompt = f"""
    Bạn là một chuyên gia tuyển dụng có kinh nghiệm. Hãy phân tích CV ứng viên và đánh giá độ phù hợp với công việc.

    THÔNG TIN CÔNG VIỆC:
    {job_detail}

    NỘI DUNG CV:
    {cv_content}

    Hãy đánh giá và trả về kết quả theo format sau:
    - Điểm đánh giá phù hợp bao nhiêu%
    - Các điểm phù hợp với công việc
    - Các điểm không phù hợp với công việc
    - Kết luận có nên tuyển hay không

    Lưu ý:
    - Điểm số từ 0-100
    - Đưa ra đánh giá khách quan và chi tiết
    - Tập trung vào các điểm phù hợp và không phù hợp chính
    """
    try:
        response_stream = call_gemini_api(analysis_prompt, stream=True)
        if isinstance(response_stream, dict) and "error" in response_stream:
            yield json.dumps({"error": response_stream["error"]}) + "\n"
            return
        found = False
        for chunk in response_stream:
            found = True
            if hasattr(chunk, 'content') and chunk.content:
                yield json.dumps({"delta": {"content": chunk.content}}) + "\n"
        if not found:
            yield json.dumps({"error": "Không nhận được phản hồi từ AI."}) + "\n"
    except Exception as e:
        error_response = {
            "error": f"Lỗi khi phân tích CV: {str(e)}",
            "cv_content": cv_content[:200] + "..." if len(cv_content) > 200 else cv_content,
            "job_detail": job_detail[:200] + "..." if len(job_detail) > 200 else job_detail
        }
        yield json.dumps(error_response) + "\n"

class WebSearchInput(BaseModel):
    input: str = Field(description="Nội dung cần tìm kiếm trên internet để cập nhật thêm thông tin trả lời.")

@tool("web_search", args_schema=WebSearchInput, return_direct=True)
def web_search(input: str):
    """
    Tìm kiếm thông tin trên internet dựa vào nội dung người dùng cung cấp.
    """
    results = DDGS().text(input, max_results=5, region="vn-vi")
    return list(results)

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("stream_interface.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/danhgiacv", response_class=HTMLResponse)
async def cv_evaluation_page():
    with open("cv_evaluation.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.get("/foodaiagent", response_class=HTMLResponse)
async def food_ai_agent_page():
    with open("foodaiagent.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/stream")
def stream_response(request: MessageRequest):
    return StreamingResponse(event_stream(request.input), media_type="application/json")

@app.post("/cvanalysis")
async def analyze_cv(job_detail: str = Form(...), cv_file: UploadFile = File(...)):
    # Kiểm tra file có phải PDF không
    if not cv_file.filename.lower().endswith('.pdf'):
        return {
            "error": "Chỉ chấp nhận file PDF",
            "filename": cv_file.filename
        }
    
    # Đọc nội dung file PDF
    cv_content = read_pdf(cv_file)
    
    # Sử dụng hàm phân tích CV với Gemini API
    return StreamingResponse(
        event_stream_analysis_cv(cv_content, job_detail), 
        media_type="application/json"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main1:app", host="0.0.0.0", port=8000, reload=True)

