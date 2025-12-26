import requests
import bs4
import json

KEYWORDS = ['дизайн', 'фото', 'web', 'python']


def checking_the_keyword_in_the_article(text_article, keywords):
    """Проверяет наличие ключевых слов в тексте."""
    if not text_article:
        return False
    
    text_article = text_article.lower()
    
    for keyword in keywords:
        if keyword.lower() in text_article:
            return True
    
    return False


response = requests.get('https://habr.com/ru/articles/')
soup = bs4.BeautifulSoup(response.text, features='lxml')
article_list = soup.select('article.tm-articles-list__item')

print(len(article_list))

parsed_data = []

for article in article_list:
    title_link = 'https://habr.com' + article.select_one('a.tm-article-datetime-published')['href']
    
    response = requests.get(title_link)
    soup = bs4.BeautifulSoup(response.text, features='lxml')
    
    title = soup.select_one('h1').text.strip()
    time = soup.select_one('time')['datetime']
    text = soup.select_one('div.article-formatted-body').text.strip()
    
    if (checking_the_keyword_in_the_article(title, KEYWORDS) or 
            checking_the_keyword_in_the_article(text, KEYWORDS)):
        
        parsed_data.append({
            'time': time,
            'title': title,
            'link': title_link
        })

with open('article.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_data, f, ensure_ascii=False, indent=4)