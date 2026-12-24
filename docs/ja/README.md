<h1 align="center">Python で TikTok Shop の商品バリエーションと在庫を点検する</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

特定のサイズだけが見つからないとき、売り切れと在庫欄の空白は区別が必要です。色やサイズごとに確認します。

架空の CSV と独自の列名を使います。公式形式ではありません。[CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) は自社環境で許可された認証テストの参考です。

## クイックスタート

ルートで Python 3.12 を使います。追加パッケージは不要です。

```sh
python3 src/audit.py examples/variants.csv
python3 src/audit.py examples/variants.csv --format json > variants-report.json
```

## 8 件のうち 4 件を再確認

[variants.csv](../../examples/variants.csv) → [report.csv](../../examples/report.csv) · [report.json](../../examples/report.json)

```csv
product_id,variant_id,sku,stock,status,issues
P1,BLUE-L,CUP-02,0,sold_out,
P1,BLUE-S,CUP-01,12,in_stock,
P1,RED-S,,3,review,missing_sku
P2,TEA-L,TEA-02,6,in_stock,
P2,TEA-S,TEA-01,,review,missing_stock
P3,BOX-L,KIT-01,5,review,shared_sku
P3,BOX-S,KIT-01,2,review,shared_sku
P4,TRAY,TRAY-01,4,in_stock,
```

在庫あり 3 件、売り切れ 1 件です。RED-S は SKU がなく、TEA-S は数量が空欄です。箱の 2 種類は KIT-01 を共有しています。合計する前に対応関係を確認してください。

## 仕組み

同一日時、市場、倉庫、単位の許可済みデータを見本の列に合わせます。商品とバリエーションの組は一意です。ID は半角英数字で始め、英数字と . _ - の 64 文字以内。大文字と小文字を区別します。

[src/audit.py](../../src/audit.py) · `missing_sku` / `shared_sku` / `missing_stock` / `invalid_stock`

在庫は数字 1〜9 桁です。不明値は JSON で null、CSV で空欄となり、理由は issues に残ります。組の重複は停止、共通 SKU は全件に印を付けます。

## テスト

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[確認項目](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

購入者や注文の情報を除外し、原本は公開しないでください。認証が必要なら所有者に任せます。

## Conclusion

4 件を確認してから判断します。店舗の更新や [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) への送信はありません。

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by TikTok Shop.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
