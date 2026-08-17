import re
import bleach

class DataSanitizer:
    def __init__(self):
        self.email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        self.phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'

    def clean_html(self, raw_text: str) -> str:
        if not raw_text:
            return ""
        return bleach.clean(raw_text, tags=[], strip=True).strip()

    def mask_pii(self, text: str) -> str:
        text = re.sub(self.email_pattern, "[EMAIL_PROTEGIDO]", text)
        text = re.sub(self.phone_pattern, "[TELEFONO_PROTEGIDO]", text)
        return text

    def sanitize_for_ai(self, text: str) -> str:
        text_cleaned = self.clean_html(text)
        return self.mask_pii(text_cleaned)

# --- PRUEBA RÁPIDA DEL MÓDULO ---
if __name__ == "__main__":
    sanitizer = DataSanitizer()
    dirty_input = "<script>alert('hack')</script> Contactar a usuario@email.com o al 555-123-4567."
    
    print("🔒 Probando módulo de seguridad...")
    print(f"📥 Entrada sucia: {dirty_input}\n")
    print(f"🛡️ Salida limpia: {sanitizer.sanitize_for_ai(dirty_input)}")