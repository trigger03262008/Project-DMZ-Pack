# Project DMZ Pack

Minecraft Java 1.20.1 / Forge 向けの進行調整用データパック。最初の収録範囲は First Steel Test02（鋼鉄の初回製造まで）。必要なMODは別途導入してください。

## プレイテスト

1. DMZ Loot 0.7.0、Create、Create: The Factory Must Grow が動く環境でワールドをコピーする。
2. コピーの `datapacks/Project-DMZ-Pack/pack.mcmeta` が見えるようにこのリポジトリを配置する。GitHub の Download ZIP は展開して中のフォルダーを置く。下記のビルド済みZIPを使う場合は展開不要。Test01・Test02との重複導入を避ける。
3. ワールドを開き、`/datapack list enabled` で有効化を確認。チート権限があれば `/function dmzsteel:kit` で初期材料を受け取れる。
4. [仮素材の対応と試験手順](README.txt) に沿って鋳鉄、TFMG高炉、鋼鉄の順に確認する。高炉補強材のレシピは変更しない。

棚の置換関数は実行者の周囲にある対象ブロックすべてを書き換える。ワールドのコピーでのみ使用を推奨。建物の自動判定は未実装。

## 開発

- `data/create/` に既存レシピの上書き、`data/dmzsteel/` に追加レシピ・進捗・試験関数・戦利品定義、`data/forge/` に戦利品の登録を置く。
- 新しいアイテム・液体は各DMZモジュール側で管理する。このテスト版では既存のLootアイテムを仮素材として使う。
- Python 3.9以上で `python build.py` を実行すると、静的チェック後に `dist/Project-DMZ-Pack.zip` を生成する。外部パッケージやCIは不要。
- 静的チェックはMODのレジストリ照合や実機での製鋼試験を含まない。
