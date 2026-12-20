# GLBの既存調査
候補 | 許諾・更新・規模 | 対応と不足
---|---|---
[glTF Transform](https://github.com/donmccurdy/glTF-Transform) | MIT、4.5.1で確認、最新公開日未確認 | inspect でシーン・メッシュ・テクスチャ・アニメ等の表、CSV、Markdown。npm検索でも @gltf-transform/cli を確認したが詳細ページ取得不可

glTF Transform の inspect --help を確認。今回は標準ライブラリでJSONチャンクを直接読み、外部参照に触れず日本語・JSON集計とGodot警告を返す指定のため、必要な統計だけを実装。変換・詳細調査は既存CLIへ。
[glTF 2.0仕様](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)、[Godot 4.7の登録処理](https://raw.githubusercontent.com/godotengine/godot/4.7/modules/gltf/gltf_document.cpp)を確認。Godot 4.7.2 headless で GLTFDocument.get_supported_gltf_extensions() を実行し13項目を取得。
