from openai import OpenAI
from openai.agents import Agent, tool
from tools.scraping import scrape_url
from tools.classify import analyze_sentiment, analyze_urgency

@tool
def clipping_analise(url: str):
    texto = scrape_url(url)
    sentimento = analyze_sentiment(texto)
    urgencia = analyze_urgency(texto)

    if sentimento == "negativo":
        destino = "Encaminhar à Mídia"
    elif sentimento == "positivo" and urgencia == "alta":
        destino = "Destacar como conquista"
    else:
        destino = "Monitorar"

    return {
        "sentimento": sentimento,
        "urgencia": urgencia,
        "sugestao": destino
    }

agent = Agent(tools=[clipping_analise])
