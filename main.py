import sys
from src.scraper import WebScraper
from src.security import DataSanitizer
from src.ai_processor import AIProcessor
from src.exporter import DataExporter

def ejecutar_pipeline():
    print("=" * 60)
    print("🚀 INICIANDO PIPELINE: SCRAPING + SEGURIDAD + IA + GOOGLE SHEETS")
    print("=" * 60)

    # 1. Parámetros del flujo
    url_objetivo = "http://quotes.toscrape.com/"
    idiomas_solicitados = ["español", "francés"]
    archivo_csv = "resultado_pipeline.csv"
    nombre_hoja_sheets = "Datos-Scraping-IA"

    # 2. Inicializar módulos
    scraper = WebScraper()
    sanitizador = DataSanitizer()
    procesador_ia = AIProcessor()
    exportador = DataExporter(ruta_csv=archivo_csv)

    # 3. Scraping
    print("\n[1/4] 🌐 Extrayendo datos web...")
    citas_extraidas = scraper.extraer_citas(url_objetivo)
    
    if not citas_extraidas:
        print("❌ No se pudieron obtener datos. Abortando.")
        sys.exit(1)

    lote_trabajo = citas_extraidas[:3]
    print(f"-> {len(citas_extraidas)} citas extraídas. Procesando lote de {len(lote_trabajo)}...")

    # 4. Seguridad e IA
    registros_finales = []
    print("\n[2/4 y 3/4] 🛡️ Sanitizando y 🤖 Procesando con IA...")
    for indice, item in enumerate(lote_trabajo, start=1):
        texto_original = item.get("cita", "")
        autor = item.get("autor", "Desconocido")

        texto_seguro = sanitizador.sanitize_for_ai(texto_original)

        resultado_ia = procesador_ia.procesar_texto_estructurado(
            texto_sanitizado=texto_seguro,
            idiomas_destino=idiomas_solicitados
        )

        fila_consolidada = {
            "ID": indice,
            "Autor": autor,
            "Texto_Original": texto_original,
            "Texto_Sanitizado": texto_seguro,
            **resultado_ia
        }
        registros_finales.append(fila_consolidada)
        print(f"  ✓ Registro {indice}/{len(lote_trabajo)} completado.")

    # 5. Exportación local y en la nube
    print("\n[4/4] 📊 Exportando datos...")
    exportador.exportar_a_csv(registros_finales)
    exportador.exportar_a_google_sheets(registros_finales, nombre_hoja=nombre_hoja_sheets)

    print("\n" + "=" * 60)
    print("✨ PIPELINE COMPLETADO EXITOSAMENTE ✨")
    print("=" * 60)


if __name__ == "__main__":
    ejecutar_pipeline()