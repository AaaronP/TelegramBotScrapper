import cloudscraper
from bs4 import BeautifulSoup

def web_scrap():
    scraper = cloudscraper.create_scraper()
    stringBuilder = ""

    i = 0
    while(True):
        r = scraper.get(f'https://extremetechcr.com/product-category/componentes/procesadores/page/{i}')
        soup = BeautifulSoup(r.text, features="html.parser")

        notFoundElement = soup.find("h3", class_="title")
        if notFoundElement != None and notFoundElement.get_text(strip=True) == "No encontrada":
            break

        products = soup.find_all("div", class_="product-element-bottom")

        for product in products:
            nombre = product.find("h3", class_="wd-entities-title").get_text(strip=True)
            precio = product.find("span", class_="price").get_text(strip=True)
            stringBuilder += nombre + " " + precio + '\n' + "-"*10 + '\n'
            print(nombre, precio)
            print("-"*10)

        i+=1

    return stringBuilder
