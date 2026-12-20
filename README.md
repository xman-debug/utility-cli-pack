# utility-cli-pack

> Six practical CLIs for HTML, MP4, audio, sprites, color palettes, and GLB models. AI-assisted development.

日常の制作作業で使う、小さな単一ファイルCLIを6本まとめたものです。
どれも「ローカルファイルを1つ調べて、結果を人間向け表示かJSONで返す」
形にそろえてあり、終了コードで合否が分かります。

> このプロジェクトはAIの支援を受けて開発されました（AI-assisted development）。
> 各ツールの `SURVEY.md` には、既存ツールを調べたうえで何が不足していて
> 何を足したかを記録しています。

## 一覧

| ツール | 概要 | 依存 |
|---|---|---|
| [html-diet](html-diet/) | 単一HTMLの容量内訳（data URL・script・style等）と予算判定。どこを削れば効くか順位付けする | Python 3 標準ライブラリ |
| [mp4-iphone](mp4-iphone/) | MP4がiPhone再生向きの条件（H.264 / yuv420p / 解像度 / fps / AAC / faststart）を満たすか検査し、`--fix` で再エンコードして直す | Python 3、ffmpeg / ffprobe（libx264・AAC） |
| [audio-qa](audio-qa/) | WAV / MP3 / OGG のピーク・RMS（dBFS）、前後の無音区間、クリッピングの疑いを測る | Python 3、ffmpeg / ffprobe |
| [sprite-slice](sprite-slice/) | スプライトシートを格子指定または透明行・列の自動検出で切り出し、座標を `atlas.json` に記録する | Python 3、Pillow |
| [palette-css](palette-css/) | 画像の主要色を抽出して CSS変数（`palette.css`）と見本HTMLを生成。白・黒文字とのコントラスト比付き | Python 3、Pillow |
| [glb-summary](glb-summary/) | GLB（glTFバイナリ）のメッシュ・頂点・三角形・テクスチャ・寸法・アニメーション長を集計し、Godot非対応の拡張を警告する | Python 3 標準ライブラリ |

## 共通の約束

- 各ツールのディレクトリで `./ツール名 --help` が使えます。`--version` 対応。
- `--json` を付けると標準出力にJSONを返します（処理不能時も `error` を含むJSON）。
- 終了コードは 正常 `0` / 問題検出・処理不能 `1` / 引数不正 `2` です。
- 入力はローカルファイルのみで、ネットワークアクセスはしません。
  レポートにはURLやファイル内容そのものを含めない設計です
  （`glb-summary` はモデル内の通常の名前を表示するため、
  個人名などをモデルに含めないでください）。

## 使い方

```sh
cd html-diet
./html-diet page.html --budget 2MB --json

cd ../mp4-iphone
./mp4-iphone input.mp4 --json
./mp4-iphone input.mp4 --fix output.mp4
```

詳しい仕様と制限は各ツールの `README.md` を参照してください。

## 依存関係

- **Python 3**（3.12で検証）
- **ffmpeg / ffprobe** — `mp4-iphone` と `audio-qa` で使用。
  `mp4-iphone --fix` には libx264 とAACエンコーダが必要です。
- **Pillow** — `sprite-slice` と `palette-css` で使用（`pip install Pillow`）。

## テスト

各ツールに一時データを生成して検証する `test.py` が付いています。

```sh
cd html-diet && python3 test.py
```

ffmpeg / Pillow が必要なツールのテストは、それらが入った環境で実行してください。

## 注意

- `mp4-iphone` の合格条件は独自の互換性の目安であり、実機での再生を保証しません。
- `glb-summary` のGodot対応拡張一覧は Godot 4.7.2 標準ビルド時点の固定リストです。
  別バージョンでは `SUPPORTED` の再確認が必要です。
- 既存ツールの調査記録（`SURVEY.md`）の版数・ライセンス情報は調査時点のものです。

## 商標について

FFmpeg、Pillow、Godot、iPhone などの名称は、各権利者の商標または登録商標です。
本プロジェクトはこれらの事業者とは提携・公認関係にありません。
名称は依存ツール・対象形式の説明のためにのみ使用しています。

## ライセンス

MIT License（[LICENSE](LICENSE) を参照）。
