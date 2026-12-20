# sprite-slice
Python 3 + Pillow。フォルダ内で実行。

    ./sprite-slice sheet.png --grid 4 2 --trim -o frames --json
    ./sprite-slice sheet.png --auto -o auto
    python3 test.py

格子は列・行の順で割り切れる場合のみ。自動は全透明行で帯に分け、帯内の全透明列で分割。接触や離れたパーツに注意。自動では区切り自体は含めない。--trim は各枠内の余白を除く。全透明の格子枠はサイズを保つ。左上原点px、行優先で frame-0001.png から保存。atlas.json と --json は元画像の size と切出し後の frames を返す。

--force で同名の通常ファイルのみ上書き。古い別名ファイルは残るため新規ディレクトリ推奨。書込途中の障害では一部が残る。終了値は成功0、検出・入出力エラー1、引数不正2。--json 時のエラーは標準出力。
