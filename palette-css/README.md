# palette-css
Python 3 + Pillow。フォルダ内で実行。

    ./palette-css art.png -o colors -n 8 --json
    python3 test.py

palette.css の :root で --color-1 から定義。palette.html は単体閲覧可能。JSON の colors は推定頻度降順、lightness は HSL 明度%、luminance は相対輝度、white / black は各背景に対する文字の比（対1、小数2桁丸め）。判定境界では丸めに注意。
最大1〜256色。先頭画像を長辺1024px以内に最近傍縮小し完全透明を除外。半透明は元のRGB、sRGB想定でICC変換なし。細部が落ちる場合あり。

--force で同名の通常ファイルのみ上書き。古い別名ファイルは残るため新規ディレクトリ推奨。書込途中の障害では一部が残る。終了値は成功0、検出・入出力エラー1、引数不正2。--json 時のエラーは標準出力。
