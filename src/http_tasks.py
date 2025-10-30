import requests
import time
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def fetch_url(url: str, timeout: int = 5, retries: int = 3, backoff_factor: float = 1.5):
    """
    Descarga el contenido de una URL con timeout y reintentos exponenciales (backoff).
    """
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            logging.info(f"✅ Éxito en {url} (intento {attempt})")
            return {"url": url, "status": response.status_code, "length": len(response.text)}
        except requests.RequestException as e:
            wait = backoff_factor ** attempt
            logging.warning(f"⚠️ Error en {url} (intento {attempt}): {e}. Reintentando en {wait:.1f}s...")
            time.sleep(wait)
    logging.error(f"❌ Falló definitivamente: {url}")
    return {"url": url, "status": None, "length": 0}
