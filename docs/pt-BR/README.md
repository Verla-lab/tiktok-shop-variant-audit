<h1 align="center">Como auditar variantes e estoque do TikTok Shop com Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Um tamanho sumiu porque esgotou ou porque o campo veio vazio? Confira cada variante antes de ajustar o estoque.

Os dados são fictícios e as colunas são próprias, não oficiais. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) é uma referência para testes de verificação autorizados em ambiente próprio.

## Início rápido

Na raiz, use Python 3.12, sem pacotes extras.

```sh
python3 src/audit.py examples/variants.csv
python3 src/audit.py examples/variants.csv --format json > variants-report.json
```

## Quatro das oito variantes precisam de revisão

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

Três têm estoque e uma está esgotada. Falta o SKU de RED-S e a quantidade de TEA-S. Duas caixas usam KIT-01. Confira o vínculo antes de somar.

## Como funciona

Mapeie uma exportação autorizada da mesma data, mercado, depósito e unidade. O par produto e variante deve ser único. Códigos diferenciam maiúsculas, começam com letra ou número ASCII e aceitam . _ - até 64 caracteres.

[src/audit.py](../../src/audit.py) · `missing_sku` / `shared_sku` / `missing_stock` / `invalid_stock`

O estoque aceita de 1 a 9 dígitos. Valores ausentes ou inválidos ficam em branco no CSV e como null no JSON. Consulte issues. Pares duplicados interrompem a leitura e SKUs compartilhados marcam todas as linhas afetadas.

## Testes

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Lista de revisão](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

Exclua dados de compradores, pedidos e chaves. Mantenha os originais fora do Git. Se houver verificação, pare e chame o titular.

## Conclusion

Confira as quatro linhas antes de ajustar o estoque. A ferramenta não altera a loja nem envia dados ao [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by TikTok Shop.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
