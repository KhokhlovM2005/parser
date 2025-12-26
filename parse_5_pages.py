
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


parsed_data = []
base_url = 'https://habr.com/ru/articles/'

for page in range(1, 6):
    page_url = f'{base_url}page{page}/'
    response = requests.get(page_url)
    
    print(response)
    
    soup = bs4.BeautifulSoup(response.text, features='lxml')
    arctical_list = soup.select('article.tm-articles-list__item')
    
    for artical in arctical_list:
        title_link = 'https://habr.com' + artical.select_one('a.tm-title__link')['href']
        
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

with open('article_5_page.json', 'w', encoding='utf-8') as f:
    json.dump(parsed_data, f, ensure_ascii=False, indent=4)
