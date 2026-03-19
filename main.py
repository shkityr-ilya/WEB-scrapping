import requests
from bs4 import BeautifulSoup
import json

URL = "https://habr.com/ru/articles/"
KEYWORDS = ["дизайн", "фото", "web", "python"]

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0"
}

response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

no_data = []
yes_data = []

if response.status_code != 200:
    print(f"❗Ошибка при работе с {URL}")
else:
    articles = soup.find_all("article", class_="tm-articles-list__item")
    for article in articles:

        # Заголовки
        titles = article.find("h2", class_="tm-title tm-title_h2")
        if titles:
            title = titles.text.strip()
        else:
            print("❗Заголовок отсутствует")

        # Основной текст
        bodys = article.find("div", class_="article-formatted-body")
        if bodys:
            body = bodys.text.strip()
        else:
            print("❗Текст отсутствует")

        # Дата
        datas = article.find("time")
        if datas:
            data = datas['title']
        else:
            print("❗Дата отсутствует")

        # Ссылка
        links = article.find("a", class_="tm-title__link")
        if links:
            link = "https://habr.com" + links["href"]
        else:
            print("❗Ссылка отсутствует")

        # Ключи
        for keys in KEYWORDS:
            if (keys in body) or (keys in title):
                yes_data.append(
                    {"Дата: ": data, "Заголовок: ": title, "Ссылка: ": link}
                )
                break
            else:
                no_data.append(
                    {"Дата: ": data, "Заголовок: ": title, "Ссылка: ": link}
                )
                break

if len(yes_data) > 0:
    with open("yesdata.json", "w", encoding="UTF8") as file:
        json.dump(yes_data, file, ensure_ascii=False, indent=2)
    print("✅ Все данные сохранены в файле yesdata.json.")
else:
    print("❌ Статьи по заданным ключевым словам отсутствуют\n")
    user_input = input("Желаете просмотреть другие статьи: (ДА/НЕТ)?: ").lower().strip()
    if user_input == "да":
        print("\n🌍 ДРУГИЕ НОВОСТИ ИЗ МИРА IT\n")
        with open("no_data.json", "w", encoding="UTF8") as file:
            json.dump(no_data, file, ensure_ascii=False, indent=2)
        print("✅ Все данные сохранены в файле no_data.json.")
    else:
        print('\n🔥Всего доброго. Отличного дня. И хорошего настроения!🔥')
