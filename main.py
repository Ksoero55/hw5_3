import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/all/'

def main():
    response = requests.get(URL)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'html.parser')

    articles = soup.find_all('article')

    for article in articles:
        # Дата публикации
        date_tag = article.find('time')
        date = date_tag['datetime'].split('T')[0] if date_tag else 'Дата не найдена'

        # Заголовок и ссылка
        title_tag = article.find('h2')
        if not title_tag:
            continue
        a_tag = title_tag.find('a')
        if not a_tag:
            continue
        title = a_tag.text.strip()
        link = 'https://habr.com' + a_tag['href']

        # Текст preview (анонс)
        preview_div = article.find('div', class_='article-formatted-body')
        preview_text = preview_div.text.lower() if preview_div else ''

        # Проверяем ключевые слова в preview
        if any(keyword.lower() in preview_text for keyword in KEYWORDS):
            print(f"{date} – {title} – {link}")

if __name__ == '__main__':
    main()