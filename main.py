from src.habr_parser import HabrParser

url = "https://habr.com/ru/articles/1107748/"

parser = HabrParser()
comments = parser.parse_pages(url)

print(f"Комментарии: {parser.comments_url(url)}")
print(f"Найдено: {len(comments)}")

for comment in comments[:5]:
    print(comment["id"], comment["name"], comment["message"][:100])
