from bs4 import BeautifulSoup
import httpx

def scrape_url(url: str) -> str:
    try:
        response = httpx.get(url, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        texts = [p.get_text() for p in soup.find_all('p')]
        return '\n'.join(texts[:10])
    except Exception as e:
        return f"Erro ao acessar {url}: {e}"
