"""
Viết thành một tool để về sau sử dụng gắn vào AI Agent
"""
from duckduckgo_search import DDGS
from langchain_core.tools import tool
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI


# Create LLM class
llm = ChatGoogleGenerativeAI(
    model= "gemini-2.0-flash", # replace with "gemini-2.0-flash"
    temperature=1.0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    google_api_key="AIzaSyAcQxAQ5bGMojO95eB7tpbfhGdzQLedhE0"
)

# Bind tools to the model
react_agent = llm.bind_tools([web_search])

# Test the model with tools
res = react_agent.invoke([{
                "role": "system",
                "content": "Bạn là AVA, trợ lý số của công ty cổ phần MISA.",
            },
             {
                "role": "system",
                "content": f'''Thông tin bổ sung:
                            - Thời gian hiện tại: {get_current_time()}''',
            },
            {
                "role": "user",
                "content": "MISA cam kết 2500 tỷ làm gì?",
            }])
print(res.content)

class WebSearchInput(BaseModel):
    input: str = Field(description="Nội dung cần tìm kiếm trên internet để cập nhật thêm thông tin trả lời.")

@tool("web_search", args_schema=WebSearchInput, return_direct=True)
def web_search(input: str):
    """
    Tìm kiếm thông tin trên internet dựa vào nội dung người dùng cung cấp.
    """
    results = DDGS().text(input, max_results=5, region="vn-vi")
    return results


