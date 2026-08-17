import os
import json
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
from openai import OpenAI

# Cargar variables de entorno (.env)
load_dotenv()

class AIProcessor:
    """
    Clase encargada de procesar textos limpios con IA y devolver
    datos estructurados en formato diccionario/JSON para exportación.
    """

    def __init__(self):
        # Clave API de Groq
        self.api_key = os.getenv("GROQ_API_KEY")
        
        if self.api_key:
            self.client = OpenAI(
                base_url="https://api.groq.com/openai/v1",
                api_key=self.api_key
            )
        else:
            self.client = None
            print("⚠️ Advertencia: No se encontró 'GROQ_API_KEY' en el archivo .env")

    def procesar_texto_estructurado(
        self, 
        texto_sanitizado: str, 
        idiomas_destino: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Procesa el texto y genera un diccionario estructurado con:
        - Traducción a los idiomas elegidos por el usuario (1, 2 o los que pida).
        - Sentimiento general (Positivo, Negativo, Neutro).
        - Resumen ejecutivo breve de una sola frase.

        :param texto_sanitizado: Texto limpio procesado por el módulo de seguridad.
        :param idiomas_destino: Lista de idiomas (ej: ["español"] o ["español", "francés"]).
        :return: Diccionario con los campos estructurados para la tabla final.
        """
        if idiomas_destino is None:
            idiomas_destino = ["español"]

        if not self.client:
            print("❌ Error: Falta configurar la clave API en el archivo .env")
            return {
                "Sentimiento": "Desconocido",
                "Resumen": "Error: Sin API Key",
                **{f"Traduccion_{idioma.capitalize()}": "No disponible" for idioma in idiomas_destino}
            }

        if not texto_sanitizado or len(texto_sanitizado.strip()) == 0:
            return {
                "Sentimiento": "Neutro",
                "Resumen": "Texto vacío",
                **{f"Traduccion_{idioma.capitalize()}": "" for idioma in idiomas_destino}
            }

        # Especificamos exactamente el esquema JSON que debe retornar
        campos_traduccion = ", ".join([f'"{idioma}": "traducción aquí"' for idioma in idiomas_destino])
        
        instrucciones_sistema = (
            "Eres un motor de procesamiento de datos estructurados. "
            "Debes responder ÚNICAMENTE con un objeto JSON válido, sin explicaciones ni formato markdown adicional. "
            f"El JSON debe tener exactamente esta estructura:\n"
            "{\n"
            f'  "traducciones": {{ {campos_traduccion} }},\n'
            '  "sentimiento": "Positivo | Negativo | Neutro",\n'
            '  "resumen": "Resumen ejecutivo en una sola frase"\n'
            "}"
        )

        try:
            respuesta = self.client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": instrucciones_sistema},
                    {"role": "user", "content": f"Texto a procesar:\n{texto_sanitizado}"}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )

            # Convertimos la respuesta JSON a diccionario de Python
            contenido_json = json.loads(respuesta.choices[0].message.content)
            
            # Construimos la fila limpia y plana para la tabla de datos
            fila_resultado = {
                "Sentimiento": contenido_json.get("sentimiento", "Neutro"),
                "Resumen": contenido_json.get("resumen", "")
            }

            # Agregamos las columnas de traducción solicitadas
            traducciones = contenido_json.get("traducciones", {})
            for idioma in idiomas_destino:
                fila_resultado[f"Traduccion_{idioma.capitalize()}"] = traducciones.get(idioma, "")

            return fila_resultado

        except Exception as error:
            print(f"❌ Error al estructurar datos con IA: {error}")
            return {
                "Sentimiento": "Error",
                "Resumen": f"Error: {error}",
                **{f"Traduccion_{idioma.capitalize()}": "Error" for idioma in idiomas_destino}
            }


# --- PRUEBA RÁPIDA LOCAL ---
if __name__ == "__main__":
    print("🤖 Probando Procesamiento Estructurado...")
    procesador = AIProcessor()

    texto_ejemplo = (
        "The world as we have created it is a process of our thinking. "
        "It cannot be changed without changing our thinking."
    )

    print(f"\n📥 Entrada cruda:\n{texto_ejemplo}\n")

    # Ejemplo: Cliente que pide traducción a 2 idiomas (Español e Inglés/Francés)
    idiomas_cliente = ["español", "francés"]
    
    print(f"⚙️ Procesando para idiomas: {idiomas_cliente}...\n")
    datos_limpios = procesador.procesar_texto_estructurado(
        texto_sanitizado=texto_ejemplo, 
        idiomas_destino=idiomas_cliente
    )

    print("📊 Diccionario estructurado resultante (Listo para Excel/CSV/Google Sheets):")
    print(json.dumps(datos_limpios, indent=2, ensure_ascii=False))