# 🚀 Pipeline Inteligente: Web Scraping + Sanitización de Seguridad + IA Multilingüe + Google Sheets

Pipeline automatizado en Python que extrae datos web, aplica filtros de ciberseguridad y sanitización de información personal identificable (PII), procesa y traduce el contenido a múltiples idiomas mediante modelos de lenguaje (LLMs) y exporta los resultados simultáneamente a formatos locales (CSV) y a la nube (Google Sheets).

---

## 📌 Arquitectura del Sistema

El proyecto sigue una arquitectura modular y desacoplada:

```text
IA-Seguridad-Scraping/
├── src/
│   ├── __init__.py
│   ├── scraper.py          # Extracción controlada de datos web (BeautifulSoup4 / Requests)
│   ├── security.py         # Sanitización HTML y enmascaramiento de PII (Bleach / Regex)
│   ├── ai_processor.py     # Análisis de sentimiento, resumen y traducción estructurada (JSON)
│   └── exporter.py         # Exportación dual a CSV y Google Sheets API (Pandas / GSpread)
├── main.py                 # Orquestador del flujo de trabajo completo
├── .env.example            # Plantilla de variables de entorno
├── .gitignore              # Protección de credenciales y entornos virtuales
├── requirements.txt        # Dependencias del proyecto
└── README.md               # Documentación técnica