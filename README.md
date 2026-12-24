<h1 align="center">How to Audit TikTok Shop Variants and Inventory with Python</h1>

[English](README.md) · [简体中文](docs/zh-CN/README.md) · [日本語](docs/ja/README.md) · [Español](docs/es/README.md) · [Português](docs/pt-BR/README.md) · [한국어](docs/ko/README.md)

## Introduction

A TikTok Shop product has stock, but one size has disappeared from the listing. Is it sold out or did the export lose a field? This Python audit checks each variant before you change any inventory.

It runs on a fictional CSV in a project-specific format, not a live store or an official template. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) is relevant only to separate verification tests on systems you control.

## Quick Start

From the repository root, run Python 3.12. No packages or keys are needed.

```sh
python3 src/audit.py examples/variants.csv
python3 src/audit.py examples/variants.csv --format json > variants-report.json
```

## Eight variants, four to review

[variants.csv](examples/variants.csv) → [report.csv](examples/report.csv) · [report.json](examples/report.json)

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

Three rows have stock and one has a confirmed zero. RED-S has three units but no SKU. TEA-S has no stock value. Both box sizes share KIT-01: confirm the mapping before adding their quantities together.

## How it works

Map one authorized snapshot to these exact headers. Keep one market, location and unit. Each product_id and variant_id pair must be unique. Treat IDs as text: 1–64 ASCII letters, digits, dots, underscores or hyphens, starting with a letter or digit. SKU comparisons are case-sensitive.

[src/audit.py](src/audit.py) · `missing_sku` / `shared_sku` / `missing_stock` / `invalid_stock`

Stock accepts 1–9 digits. Missing or invalid counts become null in JSON and blank in CSV. The issues column explains why. A duplicate variant identity stops the file; a shared SKU flags every affected row. Open the CSV with identifier columns set to text.

## Testing

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Engineering checklist](REVIEW.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

## Responsible Use

Use only your own or authorized catalog files. Exclude buyers, orders and credentials. Keep originals out of Git. If obtaining an export requires verification, stop for the account owner.

## Conclusion

Review the four flagged variants before making stock decisions. The script changes no store data and sends nothing to [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by TikTok Shop.

Developer sharing CapSolver integration examples.

## License

[MIT](LICENSE)
