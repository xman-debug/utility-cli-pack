# 音声検査調査
- [AQC](https://github.com/schtschenok/aqc)（MIT、18コミット、更新日未確認）はルールとJSON報告に対応。追加Python環境と設定ファイルを要し、単一ファイルの共通CLIではない。
- [audio-diag](https://pypi.org/project/audio-diag/)（MIT、2026-10-28版）はFFmpegと追加Python依存のステレオマスター向け詳細解析。追加導入禁止で、匿名の標準出力と終了値の要件も確認できず。
- 既存の音声解析実装では非WAV変換が48kHz/mono固定で隣接一時ファイルを使うものがあった。ffprobeとFFmpegのPCM出力で元のレート・全チャンネルを維持し、dBFS計算、端の無音・クリップ疑い、匿名JSONを追加する。
