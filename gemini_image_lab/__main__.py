from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

# client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# response = client.models.generate_content(
#     model="models/gemini-2.5-flash",
#     contents="Explicame qué es la inteligencia artificial en simple"
# )

# print(response.text)

api_key = os.getenv("GEMINI_API_KEY")

print("Proyecto funcionando")
print("API KEY cargada:", bool(api_key))