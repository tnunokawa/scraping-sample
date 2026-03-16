import csv
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


BASE_URL = "https://books.toscrape.com/"
START_URL = urljoin(BASE_URL, "catalogue/page-1.html")
OUTPUT_CSV = "books.csv"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
}

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}

# html取得。
def fetch_html(url: str) -> str:
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    response.encoding = response.apparent_encoding
    return response.text

# 一覧ページから商品URLを抽出。
def get_book_links(list_page_url: str) -> list[str]:
    html = fetch_html(list_page_url)
    soup = BeautifulSoup(html, "html.parser")

    book_links = []
    articles = soup.select("article.product_pod h3 a")

    for a_tag in articles:
        relative_url = a_tag.get("href")
        if not relative_url:
            continue

        # 一覧ページの商品URLは ../ が含まれるので catalogue/ 配下に正規化
        clean_relative_url = relative_url.replace("../", "")
        full_url = urljoin(BASE_URL, f"catalogue/{clean_relative_url}")
        book_links.append(full_url)

    return book_links

# 詳細ページから必要な情報を抽出。
def parse_rating(soup: BeautifulSoup) -> int | None:
    rating_tag = soup.select_one("p.star-rating")
    if not rating_tag:
        return None

    classes = rating_tag.get("class", [])
    for class_name in classes:
        if class_name in RATING_MAP:
            return RATING_MAP[class_name]

    return None

# 詳細ページからカテゴリを抽出。
def parse_category(soup: BeautifulSoup) -> str:
    breadcrumb_links = soup.select("ul.breadcrumb li a")
    if len(breadcrumb_links) >= 3:
        return breadcrumb_links[2].get_text(strip=True)
    return ""

# 詳細ページから必要な情報を抽出。
def parse_book_detail(book_url: str) -> dict:
    html = fetch_html(book_url)
    soup = BeautifulSoup(html, "html.parser")

    title_tag = soup.select_one("div.product_main h1")
    price_tag = soup.select_one("p.price_color")
    availability_tag = soup.select_one("p.availability")

    title = title_tag.get_text(strip=True) if title_tag else ""
    price = price_tag.get_text(strip=True) if price_tag else ""
    availability = availability_tag.get_text(" ", strip=True) if availability_tag else ""
    rating = parse_rating(soup)
    category = parse_category(soup)

    return {
        "タイトル": title,
        "価格": price,
        "在庫状況": availability,
        "評価": rating,
        "商品URL": book_url,
        "カテゴリ": category,
    }

# 一覧ページURLを生成。
def iter_list_page_urls() -> list[str]:
    # Books to Scrape は全50ページ
    return [urljoin(BASE_URL, f"catalogue/page-{page}.html") for page in range(1, 51)]

# データをCSVに保存。
def save_to_csv(rows: list[dict], output_path: str) -> None:
    fieldnames = [
        "タイトル",
        "価格",
        "在庫状況",
        "評価",
        "商品URL",
        "カテゴリ",
    ]

    with open(output_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

# メイン処理。全ての一覧ページを巡回し、商品データを収集してCSVに保存。
def main() -> None:
    all_books = []

    list_page_urls = iter_list_page_urls()

    for i, list_page_url in enumerate(list_page_urls, start=1):
        print(f"[LIST] {i}/50: {list_page_url}")

        try:
            book_links = get_book_links(list_page_url)
        except Exception as e:
            print(f"  一覧ページ取得失敗: {e}")
            continue

        for j, book_url in enumerate(book_links, start=1):
            print(f"  [DETAIL] {j}/{len(book_links)}: {book_url}")

            try:
                book_data = parse_book_detail(book_url)
                all_books.append(book_data)
            except Exception as e:
                print(f"    詳細ページ取得失敗: {e}")

            time.sleep(0.2)

        time.sleep(0.5)

    save_to_csv(all_books, OUTPUT_CSV)
    print(f"\n完了: {len(all_books)}件を {OUTPUT_CSV} に保存しました。")


if __name__ == "__main__":
    main()