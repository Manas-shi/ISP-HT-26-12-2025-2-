# Написать 3 функции, которые выполняют следующие действия:
#  1. парсит страницу целиком и выводит всю информацию в консоль;
#  2. парсит все теги с id about_us через цикл for;
#  3. парсит заголовки 2 и 3 уровня и все span со страницы.
# Сайт для парсинга: https://automarine.ru/eng/index.html

import sys
import requests
from bs4 import BeautifulSoup


sys.stdout.reconfigure(encoding='utf-8')

response = requests.get('https://automarine.ru/eng/index.html')

soup = BeautifulSoup(response.text, 'html.parser')

def site_parser():
    return soup

def tags_id_parser():
    tags = soup.find('div', id='about_us')
    
    for tag in tags:
        print(tag)

def titles_parser():

    titles_h2 = soup.find_all('h2')
    titles_h3 = soup.find_all('h3')
    tags_span = soup.find_all('span')
    
    print('h2 titles:', end='\n')
    for title in titles_h2:
        print(title)

    print('h3 titles:', end='\n')
    for title in titles_h3:
        print(title)

    print('span tags:', end='\n')
    for tag in tags_span:
        print(tag)


print(site_parser())
tags_id_parser()
titles_parser()