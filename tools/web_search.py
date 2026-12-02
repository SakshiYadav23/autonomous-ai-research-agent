
from ddgs import DDGS


def web_search(query, max_results=5):
    """Search the web and try fallback queries if a search fails."""

    print(f"\n[TOOL] Searching the web for: {query}")

    search_queries = [
        query,
        "latest artificial intelligence developments",
        "artificial intelligence news and breakthroughs"
    ]

    errors = []

    for search_query in search_queries:
        print(f"\n[TOOL] Trying query: {search_query}")

        try:
            results = list(
                DDGS().text(search_query, max_results=max_results)
            )

            if not results:
                print("[TOOL] No results found. Trying another query.")
                errors.append(f"No results for: {search_query}")
                continue

            search_results = []

            for item in results:
                search_results.append({
                    "title": item.get("title", ""),
                    "body": item.get("body", ""),
                    "url": item.get("href", "")
                })

            print(f"[TOOL] Found {len(search_results)} results.")

            return {
                "success": True,
                "results": search_results,
                "used_query": search_query,
                "fallback_used": search_query != query
            }

        except Exception as error:
            print(f"[TOOL] Search error: {error}")
            errors.append(str(error))
            continue

    return {
        "success": False,
        "error": "All search attempts failed.",
        "details": errors
    }
