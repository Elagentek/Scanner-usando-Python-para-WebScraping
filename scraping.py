import cloudscraper
from playwright.sync_api import sync_playwright
import time
import re

# Validación básica de URL
def validar_url(url):
    patron = re.compile(r'^https?://[^\s/$.?#].[^\s]*$')
    return re.match(patron, url)

# Scraping con Cloudscraper
def scrape_with_cloudscraper(target_url):
    print("[*] Intentando con Cloudscraper...")
    scraper = cloudscraper.create_scraper()
    response = scraper.get(target_url)

    if "Checking your browser" in response.text or response.status_code != 200:
        print("[!] Cloudscraper no pudo pasar la protección.")
        return None
    print("[+] Cloudscraper funcionó.")
    return response.text

# Scraping con Playwright
def scrape_with_playwright(target_url):
    print("[*] Usando Playwright (navegador real)...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(target_url, timeout=60000)
        time.sleep(5)
        content = page.content()
        browser.close()
        print("[+] Playwright funcionó.")
        return content

# Función principal
def main():
    url = input("🔍 Ingresa la URL que quieres analizar: ").strip()

    if not validar_url(url):
        print("[X] URL inválida. Asegúrate de incluir http:// o https://")
        return

    html = scrape_with_cloudscraper(url)

    if html is None:
        html = scrape_with_playwright(url)

    if html:
        nombre_archivo = "resultado.html"
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"[✓] HTML guardado en {nombre_archivo}")
    else:
        print("[X] No se pudo obtener el contenido.")

if __name__ == "__main__":
    main()