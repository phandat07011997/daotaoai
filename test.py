from openai import OpenAI

client = OpenAI(
    api_key="AIzaSyAbbZP_BXAjNBFqf2L4fZXMYi8c67CURGE",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-2.0-flash",
    messages=[
        {"role": "system", "content": "Bạn là trợ lý ảo AVA được phát triển bởi công ty cổ phần MISA."},
        {
            "role": "user",
            "content": "bạn là ai?"
        }
    ]
)

print(response.choices[0].message.content)