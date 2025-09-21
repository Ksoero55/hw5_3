import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/all/'

def get_article_text(article_url):
    response = requests.get(article_url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')
    # Основной текст статьи
    content_div = soup.find('div', class_='article-formatted-body')
    if content_div:
        return content_div.text.lower()
    return ''

def main():
    response = requests.get(URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')

    articles = soup.find_all('article')

    for article in articles:
        date_tag = article.find('time')
        date = date_tag['datetime'].split('T')[0] if date_tag else 'Дата не найдена'

        title_tag = article.find('h2')
        if not title_tag:
            continue
        a_tag = title_tag.find('a')
        if not a_tag:
            continue
        title = a_tag.text.strip()
        link = 'https://habr.com' + a_tag['href']

        # Сначала проверяем preview
        preview_div = article.find('div', class_='article-formatted-body')
        preview_text = preview_div.text.lower() if preview_div else ''

        if any(keyword.lower() in preview_text for keyword in KEYWORDS):
            print(f"{date} – {title} – {link}")
            continue

        # Если в preview нет ключевых слов, проверяем весь текст статьи
        full_text = get_article_text(link)
        if any(keyword.lower() in full_text for keyword in KEYWORDS):
            print(f"{date} – {title} – {link}")

if __name__ == '__main__':
    main()