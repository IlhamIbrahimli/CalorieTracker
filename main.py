import requests
import json


class OpenFoodFacts:
    BASE_URL = "https://world.openfoodfacts.org"

    def __init__(self):
        self.headers = {
            "User-Agent": "CalorieTracker/1.0 (https://example.com;)"
        }

    def _get(self, endpoint):
        response = requests.get(
            f"{self.BASE_URL}{endpoint}",
            headers=self.headers,
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    def pretty(self, data):
        return json.dumps(data, indent=4, ensure_ascii=False)

    def product_by_barcode(self, barcode):
        return self._get(f"/api/v0/product/{barcode}.json")

    def product_name(self, barcode):
        data = self.product_by_barcode(barcode)
        return data.get("product", {}).get("product_name")

    def product_id(self, barcode):
        data = self.product_by_barcode(barcode)
        return data.get("code")

    def ingredients(self, barcode):
        data = self.product_by_barcode(barcode)
        return data.get("product", {}).get("ingredients_text")

    def nutriments(self, barcode):
        data = self.product_by_barcode(barcode)
        return data.get("product", {}).get("nutriments", {})

    def brands(self, barcode):
        data = self.product_by_barcode(barcode)
        return data.get("product", {}).get("brands")

    def categories(self, barcode):
        data = self.product_by_barcode(barcode)
        return data.get("product", {}).get("categories")

    def image_url(self, barcode):
        data = self.product_by_barcode(barcode)
        return data.get("product", {}).get("image_url")

    def search(self, query, page=1, page_size=20):
        return self._get(
            f"/cgi/search.pl?"
            f"search_terms={query}"
            f"&search_simple=1"
            f"&action=process"
            f"&json=1"
            f"&page={page}"
            f"&page_size={page_size}"
        )

    def search_products(self, query, page=1, page_size=20):
        data = self.search(query, page, page_size)
        return data.get("products", [])

    def search_names(self, query):
        return [
            p.get("product_name")
            for p in self.search_products(query)
            if p.get("product_name")
        ]

    def search_ids(self, query):
        return [
            p.get("code")
            for p in self.search_products(query)
            if p.get("code")
        ]
    

# api = OpenFoodFacts()
# api_search = api.search_products(input("Enter a product name to search: "))
# output = api.pretty(api_search)
# print(output)

