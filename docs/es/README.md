<h1 align="center">Cómo auditar variantes y existencias de TikTok Shop con Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

¿Falta una talla porque se agotó o porque la celda está vacía? Revisa cada variante antes de cambiar el inventario.

Usamos datos ficticios y columnas propias, no una plantilla oficial. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) solo se menciona para pruebas de verificación autorizadas en sistemas propios.

## Inicio rápido

Ejecuta desde la raíz con Python 3.12, sin paquetes externos.

```sh
python3 src/audit.py examples/variants.csv
python3 src/audit.py examples/variants.csv --format json > variants-report.json
```

## Cuatro de ocho variantes requieren revisión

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

Tres tienen existencias y una está agotada. A RED-S le falta el SKU y a TEA-S la cantidad. Dos cajas comparten KIT-01: confirma el vínculo antes de sumar.

## Cómo funciona

Adapta un archivo autorizado de una fecha, mercado, almacén y unidad. Cada par de producto y variante debe ser único. Los códigos distinguen mayúsculas, empiezan con letra o cifra ASCII y admiten . _ - hasta 64 caracteres.

[src/audit.py](../../src/audit.py) · `missing_sku` / `shared_sku` / `missing_stock` / `invalid_stock`

Las cantidades aceptan de 1 a 9 cifras. Los valores inválidos o ausentes quedan en blanco en CSV y como null en JSON. Revisa issues. Un par repetido detiene el proceso; un SKU compartido marca todas sus filas.

## Pruebas

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Lista de revisión](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

Excluye compradores, pedidos y claves. Guarda los originales fuera de Git. Ante una verificación, detente y avisa al titular.

## Conclusion

Revisa las cuatro filas antes de ajustar el inventario. No se modifica la tienda ni se envían datos a [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by TikTok Shop.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
