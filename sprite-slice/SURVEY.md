# 分割の既存調査
候補 | 許諾・更新・規模 | 対応と不足
---|---|---
[sprite-unpack](https://pypi.org/project/sprite-unpack/) | MIT、2021-04-20、wheel 7.7 kB | PNG分割。離れた粒子に制約。格子指定と座標JSONの同時出力を確認できず
[SpriteLab](https://github.com/GreenJoson/Spritelab) | 許諾・更新日・容量未確認 | デスクトップで格子、透明検出、トリム、JSON入力。統一CLIとアトラス生成は確認できず

ImageMagickで矩形切出しは可能。[Pillow](https://pillow.readthedocs.io/en/stable/reference/Image.html)の投影、境界、切出し、保存を使い、区切り規則、座標記録、安全なCLI出力だけを追加する。
