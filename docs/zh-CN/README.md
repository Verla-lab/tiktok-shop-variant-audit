<h1 align="center">如何用 Python 检查 TikTok Shop 商品变体和库存</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

商品明明还有库存，为什么某个尺码没了？可能是真卖完了，也可能只是导出表漏了一格。这个工具把每个颜色、尺码拆开检查，先找出值得回查的行。

示例用虚构数据和自定义表头，不是官方导出模板，也不连接店铺。[CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme) 仅作为自有系统授权验证测试的背景。

## 快速开始

在仓库根目录用 Python 3.12 运行，无需额外依赖或密钥。

```sh
python3 src/audit.py examples/variants.csv
python3 src/audit.py examples/variants.csv --format json > variants-report.json
```

## 8 个变体，4 个需要复核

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

3 行有货，1 行确认售罄。RED-S 有 3 件却缺 SKU；TEA-S 没填库存；两个包装规格共用 KIT-01。相加之前，先确认它们是否指向同一批货。

## 实现与边界

把同一日期、市场、仓库和单位的授权导出映射为样本表头。商品与变体编号的组合必须唯一。编号按文本保存，限 1–64 位，英文字母或数字开头，可含点、下划线和短横线。SKU 区分大小写。

[src/audit.py](../../src/audit.py) · `missing_sku` / `shared_sku` / `missing_stock` / `invalid_stock`

库存接受 1–9 位数字。缺失或非法数量在 JSON 中为 null，在 CSV 中留空，原因见 issues。变体身份重复时整份停止；SKU 共用时标出所有相关行。用表格软件打开时把编号列设为文本。

## 复现与验证

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[研发验收清单](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

只使用自有或获授权的商品目录。不要放入订单、买家信息或凭据，原始文件不要提交到 Git。导出遇到验证时交给账号所有者。

## Conclusion

先核对 4 个异常变体，再决定是否调库存。脚本不会改动店铺，也不会把数据发给 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=tiktok-shop-variant-audit&utm_content=repository-readme)。

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by TikTok Shop.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
