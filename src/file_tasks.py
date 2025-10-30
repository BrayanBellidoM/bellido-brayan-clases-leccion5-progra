def load_urls(file_path: str) -> list[str]:
    """
    Carga URLs desde un archivo de texto (una por línea).
    """
    with open(file_path, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]
    return urls
