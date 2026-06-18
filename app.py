import requests
import re
import csv
from bs4 import BeautifulSoup


def get_soup(url):
    respuesta = requests.get(url)
    if respuesta.status_code == 200:
        soup = BeautifulSoup(respuesta.text, 'html.parser')
        return soup, respuesta.status_code
    else:
        return None, respuesta.status_code


def get_categories ():
    url = (f'https://books.toscrape.com')
    soup , status = get_soup(url)

    if status == 200 :
        urls_themes = soup.find_all('a', href=re.compile("catalogue/category/books/"))

        urls=[]

        for url_theme in urls_themes:

            url = {
                "url" : (f'https://books.toscrape.com/'+url_theme['href']),
                "theme" : url_theme.text.strip()
            }

            urls.append(url)

        return(urls)

    else:
        print(f'Hubo un error al hacer la peticion', status)
        return None, status


def get_pagination():
    urls = get_categories()
    list_urls = []
    for categories in urls :
        url = categories['url']
        theme = categories['theme']
        soup, status = get_soup(url)

        if status == 200 :
            pages = soup.find('li', class_=re.compile("current"))
            if pages:
                page_text = pages.text.strip()
                page = re.findall(r'\d+', page_text)
                first_page = int(page[0])
                last_page = int(page[1])
                for i in range(first_page, last_page + 1):

                    if i == 1:
                        new_url = url

                    else:
                        new_url = re.sub(
                            r'index\.html$',
                            f'page-{i}.html',
                            url
                        )

                    list_urls.append({
                        'url': new_url,
                        'theme': theme
                    })

            else:
                list_urls.append({
                    'url': url,
                    'theme': theme
                })            
        else:
            print(f'Hubo un error al hacer la peticion', status)
            return None, status
    
    return list_urls


def get_books():

    urls = get_pagination()

    books = []

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    for category in urls:

        url = category['url']
        theme = category['theme']

        soup, status = get_soup(url)

        if status == 200:

            articles = soup.find_all(
                'article',
                class_='product_pod'
            )

            for article in articles:

                title = article.h3.a['title']

                price_text = article.find(
                    'p',
                    class_='price_color'
                ).text

                price = float(
                    price_text.replace('Â£', '')
                )

                routed_url = article.h3.a['href']
                book_url = routed_url.replace('../../..', '')

                rating = article.p['class']
                # rating devuelve una lista "star_rating, One" tomar el segundo valor

                rating_value = rating_map.get(rating[1], 0)

                book = {
                    "Theme": theme,
                    "Title": title,
                    "Price": price,
                    "Rating": rating_value,
                    "Url": (f'https://books.toscrape.com/catalogue'+book_url)
                }


                books.append(book)

    print(books[1])
    print(len(books))

    return books

def pass_to_excel ():
    books = get_books()
    with open('books.csv', 'w', newline='', encoding='utf-8') as file:

        writer = csv.DictWriter(
            file,
            fieldnames=['Theme', 'Title', 'Price', 'Rating' , 'Url']
        )

        writer.writeheader()

        writer.writerows(books)

pass_to_excel()