<h1 align="center">Python으로 TikTok Shop 상품 옵션과 재고 점검하기</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

특정 사이즈가 품절된 걸까요, 아니면 수량이 비어 있을까요? 재고를 바꾸기 전에 각 옵션을 확인하세요.

공식 양식이 아닌 자체 CSV와 가상 데이터입니다. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) 제품은 허가된 자체 인증 테스트의 참고 자료입니다.

## 빠른 시작

루트에서 Python 3.12로 실행하세요. 추가 패키지는 필요 없습니다.

```sh
python3 src/audit.py examples/variants.csv
python3 src/audit.py examples/variants.csv --format json > variants-report.json
```

## 옵션 8개 중 4개 재검토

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

3개는 재고가 있고 1개는 품절입니다. RED-S에는 SKU가, TEA-S에는 수량이 없습니다. 두 상자가 KIT-01을 공유하므로 합산 전에 확인하세요.

## 작동 방식

허가된 자료의 날짜, 시장, 창고와 단위를 통일하세요. 상품과 옵션의 조합은 고유해야 합니다. 코드는 영문이나 숫자로 시작하고 . _ - 등을 포함해 최대 64자입니다. 대소문자를 구분합니다.

[src/audit.py](../../src/audit.py) · `missing_sku` / `shared_sku` / `missing_stock` / `invalid_stock`

수량은 숫자 1~9자리입니다. 누락이나 오류는 CSV에서 빈칸, JSON에서 null입니다. 원인은 issues에 표시됩니다. 중복 조합은 중단하고 공유 SKU는 모두 표시합니다.

## 테스트

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[검토 항목](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

구매자 정보, 주문과 키를 제외하고 원본은 Git 밖에 보관하세요. 인증이 나오면 중단하고 소유자에게 맡기세요.

## Conclusion

재고 변경 전 네 항목을 점검하세요. 매장을 수정하거나 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) 서비스에 전송하지 않습니다.

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by TikTok Shop.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
