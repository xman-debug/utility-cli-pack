# HTML容量調査
- [Size Limit](https://github.com/ai/size-limit/)（[確認版14.3.0](https://github.com/ai/size-limit/releases)、Node＋プラグイン、ライセンスは今回未確認）。ファイル予算を扱えるが単一HTML内のdata URI別の削減順は確認できず。npm直接閲覧不可。
- [Beautiful Soup](https://pypi.org/project/beautifulsoup4/)（MIT、2026-06-07版、Python追加依存）はHTML解析ライブラリで容量判定は別途必要。
- HTMLの構文・外部参照の検査は既存の検査ツールの領分とし、本ツールは容量集計と予算判定に絞る。
- [標準HTMLParser](https://docs.python.org/3/library/html.parser.html)と[data URL仕様](https://www.rfc-editor.org/rfc/rfc2397)を利用し、原文バイト集計、匿名参照一覧、予算判定のみ追加する。
