from concurrent.futures import ThreadPoolExecutor, as_completed
from src.http_tasks import fetch_url
from src.file_tasks import load_urls
import logging
import json
import time

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def main():
    start_time = time.time()  # 🔹 Para medir el tiempo total

    urls = load_urls("data/urls.txt")

    # Número razonable de hilos
    max_workers = min(10, len(urls))
    logging.info(f"Usando ThreadPoolExecutor con max_workers={max_workers}")

    results = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(fetch_url, url): url for url in urls}

        for future in as_completed(futures):
            result = future.result()
            logging.info(f"Resultado recibido: {result}")
            results.append(result)

 
    success = sum(1 for r in results if r["status"])
    total_time = time.time() - start_time
    logging.info(f"\n📊 Resumen: {success}/{len(results)} peticiones exitosas en {total_time:.2f}s")


    with open("resultados.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)

    logging.info("📝 Resultados guardados en resultados.json")

if __name__ == "__main__":
    main()
