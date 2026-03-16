# Web Scraping Sample (Books to Scrape)

Python + BeautifulSoup を使用した  
ECサイト形式の Web ページからデータを収集するスクレイピングツールのサンプルです。

スクレイピング対象は練習用サイト  
https://books.toscrape.com/  
を使用しています。

このサイトはスクレイピング練習用に公開されているデモサイトです。

---

# 取得データ

以下の情報を取得します。

- 商品名
- 価格
- 在庫状況
- 評価
- 商品URL
- カテゴリ

取得したデータは **CSV形式** で出力されます。

---

# 処理の流れ

1. 商品一覧ページを巡回  
2. 商品URLを取得  
3. 各商品ページにアクセス  
4. 商品情報を抽出  
5. CSVファイルに保存  

ECサイトの一般的な構造

```

一覧ページ → 商品ページ → データ取得 → CSV出力

```

を想定したスクレイピングのサンプルです。

---

# 使用技術

- Python
- requests
- BeautifulSoup4

---

# ディレクトリ構成

```

scraping-sample/

src/
└ scraper.py

output/
└ books.csv

requirements.txt
README.md

```

---

# 実行方法

依存ライブラリをインストールします。

```

pip install -r requirements.txt

```

スクリプトを実行します。

```

python src/scraper.py

```

実行後、以下のCSVファイルが生成されます。

```

output/books.csv

```

---

# サンプル出力

```

title,price,availability,rating,product_url,category
A Light in the Attic,£51.77,In stock,3,[https://books.toscrape.com/catalogue/...,Poetry](https://books.toscrape.com/catalogue/...,Poetry)
Tipping the Velvet,£53.74,In stock,1,[https://books.toscrape.com/catalogue/...,Historical](https://books.toscrape.com/catalogue/...,Historical) Fiction

```

---

# 補足

このツールは以下のようなスクレイピング処理を想定した実装例です。

- 一覧ページ巡回
- 詳細ページ取得
- HTML解析
- CSV出力

サイト構造に応じて

- ページネーション対応
- SeleniumによるJSサイト対応

なども可能です。
```

