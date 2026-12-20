# MP4調査
[qtfaststart](https://github.com/danielgtaylor/qtfaststart)（[PyPI](https://pypi.org/project/qtfaststart/)、MIT、2013-08-08、Python単体）はメタデータ位置を直せるが、映像・音声判定や再エンコードは対象外。
[ffprobe](https://ffmpeg.org/ffprobe.html)と[FFmpeg](https://ffmpeg.org/ffmpeg-formats.html) 8.1.2で解析・faststart変換が可能。追加依存なし。再生互換ルールの一括判定、日本語・JSON表示、別名出力と再検査だけを補う。[Apple仕様](https://support.apple.com/en-us/111865)ではHEVCも対応。
