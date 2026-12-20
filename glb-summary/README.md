# glb-summary
Python 3 標準ライブラリ。フォルダ内で実行。

    ./glb-summary model.glb
    ./glb-summary model.glb --json
    python3 test.py

標準出力のみ。正常0、対応一覧外の拡張や解析失敗1、引数誤り2。警告でも集計を返す。Godot 4.7.2 標準ビルドの登録一覧を固定。任意拡張にはフォールバックの可能性あり。別バージョンやプラグイン利用時は SUPPORTED を再確認。

- meshes は全定義。vertices はプリミティブごとの POSITION.count 合計（共有の重複あり）。triangles はインデックス優先でモード4/5/6を集計。インスタンス倍率なし。
- textures は定義数。texture_bytes は参照画像ごとに一度、代替画像も含めた bufferView 宣言長または base64 復号長の合計。外部URI等は読まず unknown_image_sizes に計上。VRAM量ではない。
- animations の seconds は全サンプラーの最終時刻−最初の時刻。名前なしや一部の疑わしい文字列は連番に置換。通常の名前は表示するため個人名などを含めないこと。
- dimensions は既定シーン（未指定なら先頭、シーンなしならルート、ノードもなければ全メッシュ）の静止時XYZ幅。POSITION境界箱の8隅に親子変換を適用する概算。回転で過大になる場合あり。スキン、モーフ、量子化補正、拡張の変形は非対応。境界・時間情報不足は null。
- JSON上限64 MiB。バイナリ本体はスキップ。完全な妥当性検査は行わない。
