
from tools.web_search import web_search

result = web_search("Latest developments in artificial intelligence")

if result["success"]:
    for item in result["results"]:
        print("\nTitle:", item["title"])
        print("Summary:", item["body"])
        print("Source:", item["url"])
else:
    print("Search failed:", result["error"])
