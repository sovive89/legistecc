import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def analyze_sentiment(text: str) -> str:
    prompt = f"Classifique o sentimento do texto como positivo, negativo ou neutro:\n{text}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip().lower()

def analyze_urgency(text: str) -> str:
    prompt = f"Classifique a urgência do conteúdo como alta, média ou baixa:\n{text}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    return response.choices[0].message.content.strip().lower()
