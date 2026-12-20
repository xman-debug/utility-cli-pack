# html-diet
./html-diet page.html --budget 2MB --json

各ディレクトリで実行。Python 3.12で検証。--help / --version 対応。--json は標準出力にJSON（処理不能時は error）。終了値は正常0、問題・処理不能1、引数不正2。入力はローカルファイル。python3 test.py で一時データを生成して検証。

MB=100万B、MiB=1048576B。超過時のみ予算違反。UTF-8想定。割合はファイル全体比。data URLはヘッダー込みの保存量、base64_bytesはペイロードの文字列長。script/styleはタグを除く本文で埋込と重複するため候補を合算しない。一般的なMIME以外はother。参照は属性・CSSの行と方式のみ（URL非表示）。動的JS、複雑なsrcsetやCSS、壊れたHTMLは対象外。原文検索なのでコメント中も集計し、空白入りやエスケープされたbase64は不正確になり得る。内容の妥当性は検証しない。
