# mp4-iphone
./mp4-iphone input.mp4 --json

./mp4-iphone input.mp4 --fix output.mp4

各ディレクトリで実行。Python 3.12で検証。--help / --version 対応。--json は標準出力にJSON（処理不能時は error）。終了値は正常0、問題・処理不能1、引数不正2。入力はローカルファイル。python3 test.py で一時データを生成して検証。

ffprobe / ffmpeg（libx264、AAC）使用。先頭の通常映像がH.264、yuv420p、長辺1920・短辺1080以下の偶数、平均60fps以下、音声なし又は全てAAC、moovがmdatより前なら合格。これは独自の互換性の目安。端末の再生可否を保証しない。faststartはFFmpeg 8.1.2のtrace書式に依存。MP4系入力前提でブランド判別は簡易。破損全検査、HDR、可変fpsの瞬間値は対象外。

例の入出力名は仮名。--fix のみなら元の拡張子を .fixed.mp4 に変更した別名を使用。再検査合格時のみ保存し終了0。既存出力の置換は --force が必要。通常保存にはハードリンク対応が必要。再圧縮し先頭映像と先頭音声（ステレオ化）だけを保持。字幕・追加トラック等は失われる。
