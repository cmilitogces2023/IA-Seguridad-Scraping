import os
import pandas as pd
import gspread
from typing import List, Dict, Any

class DataExporter:
    """
    Clase responsable de formatear y exportar los datos procesados
    hacia archivos locales (CSV) y hojas de cálculo en la nube (Google Sheets).
    """

    def __init__(self, ruta_csv: str = "resultado_pipeline.csv", credenciales_json: str = "google_credentials.json"):
        """
        :param ruta_csv: Nombre del archivo CSV local.
        :param credenciales_json: Ruta al archivo de credenciales de Google Cloud.
        """
        self.ruta_csv = ruta_csv
        self.credenciales_json = credenciales_json

    def exportar_a_csv(self, lista_datos: List[Dict[str, Any]]) -> bool:
        """
        Exporta los registros a un archivo CSV local con codificación UTF-8.
        """
        if not lista_datos:
            print("⚠️ Advertencia: No hay registros para exportar a CSV.")
            return False

        try:
            df = pd.DataFrame(lista_datos)
            df.to_csv(self.ruta_csv, index=False, encoding="utf-8-sig")
            print(f"📁 CSV generado exitosamente: '{self.ruta_csv}' ({len(df)} filas)")
            return True
        except Exception as error:
            print(f"❌ Error al exportar a CSV: {error}")
            return False

    def exportar_a_google_sheets(self, lista_datos: List[Dict[str, Any]], nombre_hoja: str = "Datos-Scraping-IA") -> bool:
        """
        Sube los registros directamente a una hoja de cálculo en Google Sheets.

        :param lista_datos: Lista de diccionarios con los datos limpios y analizados.
        :param nombre_hoja: Título exacto de la hoja en Google Drive.
        :return: True si se sincronizó correctamente, False en caso de error.
        """
        if not lista_datos:
            print("⚠️ Advertencia: No hay registros para subir a Google Sheets.")
            return False

        if not os.path.exists(self.credenciales_json):
            print(f"❌ Error: No se encontró el archivo '{self.credenciales_json}'.")
            return False

        try:
            # Autenticación con la cuenta de servicio
            cliente_gc = gspread.service_account(filename=self.credenciales_json)
            hoja = cliente_gc.open(nombre_hoja).sheet1

            # Preparar encabezados y valores
            df = pd.DataFrame(lista_datos)
            valores = [df.columns.values.tolist()] + df.values.tolist()

            # Limpiar la hoja y volcar los datos actualizados
            hoja.clear()
            hoja.update(range_name="A1", values=valores)

            print(f"📊 Google Sheets sincronizado exitosamente: '{nombre_hoja}' ({len(df)} registros)")
            return True

        except gspread.exceptions.SpreadsheetNotFound:
            print(f"❌ Error: No se encontró la hoja '{nombre_hoja}'. Verifica el nombre y que compartiste el acceso con el bot.")
            return False
        except Exception as error:
            print(f"❌ Error al conectar con Google Sheets: {error}")
            return False


# --- PRUEBA RÁPIDA LOCAL ---
if __name__ == "__main__":
    print("💾 Probando Exportador Completo...")
    datos_prueba = [
        {
            "ID": 1,
            "Autor": "Albert Einstein",
            "Texto_Original": "The world is a process of thinking.",
            "Texto_Sanitizado": "The world is a process of thinking.",
            "Sentimiento": "Positivo",
            "Resumen": "La realidad depende del pensamiento.",
            "Traduccion_Español": "El mundo es un proceso de pensamiento.",
            "Traduccion_Francés": "Le monde est un processus de pensée."
        }
    ]

    exportador = DataExporter()
    exportador.exportar_a_csv(datos_prueba)
    exportador.exportar_a_google_sheets(datos_prueba, nombre_hoja="Datos-Scraping-IA")