# 主要色の既存調査
候補 | 許諾・更新・規模 | 対応と不足
---|---|---
[colorgram.py](https://github.com/obskyr/colorgram.py) / [PyPI](https://pypi.org/project/colorgram.py/) | MIT、公開版2018-12-27、Pillow依存 | 主要色・割合抽出。CSS、HTMLと白黒比の一括生成は確認できず

ImageMagickにも減色あり。[Pillowのquantize](https://pillow.readthedocs.io/en/stable/reference/Image.html)を再利用し、[W3Cの相対輝度・比](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)と[CSS変数](https://www.w3.org/TR/css-variables-1/)、日本語の見本をまとめる。
