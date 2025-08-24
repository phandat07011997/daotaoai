from google import genai

# Tạo client với API key trực tiếp
client = genai.Client(api_key="AIzaSyBGj5_z5j4SnvyhYl4CkfWecQYetXk00Lk")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Làm giúp tôi 1 câu đố hóc búa về con tim"
)

print(response.text)
