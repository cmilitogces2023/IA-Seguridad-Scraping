import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any

class WebScraper:
    """
    Clase encargada de realizar peticiones HTTP y extraer
    citas y autores de sitios web de forma controlada.
    """

    def __init__(self):
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0.0.0 Safari/537.36"
            )
        }

    def extraer_citas(self, url: str) -> List[Dict[str, str]]:
        """
        Extrae las citas, autores y etiquetas de una URL dada.

        :param url: Dirección web a scrapear.
        :return: Lista de diccionarios con cita, autor y tags.
        """
        try:
            respuesta = requests.get(url, headers=self.headers, timeout=10)
            respuesta.raise_for_status()

            soup = BeautifulSoup(respuesta.text, "html.parser")
            bloques_citas = soup.find_all("div", class_="quote")
            citas_extraidas = []

            for bloque in bloques_citas:
                texto_elem = bloque.find("span", class_="text")
                autor_elem = bloque.find("small", class_="author")

                if texto_elem and autor_elem:
                    # Limpiamos comillas tipográficas externas
                    texto_limpio = texto_elem.get_text(strip=True).strip('“"”')
                    autor_limpio = autor_elem.get_text(strip=True)

                    citas_extraidas.append({
                        "cita": texto_limpio,
                        "autor": autor_limpio
                    })

            return citas_extraidas

        except requests.exceptions.RequestException as error:
            print(f"❌ Error de conexión al scrapear {url}: {error}")
            return []


# --- PRUEBA RÁPIDA LOCAL ---
if __name__ == "__main__":
    print("🌐 Probando Módulo Scraper...")
    scraper = WebScraper()
    resultados = scraper.extraer_citas("http://quotes.toscrape.com/")
    print(f"✅ Se extrajeron {len(resultados)} citas.")
    if resultados:
        print(f"Ejemplo: {resultados[0]}")