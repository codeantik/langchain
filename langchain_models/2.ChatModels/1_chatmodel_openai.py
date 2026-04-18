from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="gpt-4",
    temperature=1.5,
    max_tokens=10
)

result = model.invoke("Suggest me 5 best animes?")

print(result.content)