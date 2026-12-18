# bm-next プラグイン

ビルメンNEXT の GraphQL API を、Heddleway(API ゲートウェイ)経由で Claude から使うスキル。業務・割当・スポット・検針・LINE・共有ファイル・作業のファイル・Excel 帳票テンプレートを扱う。トークンの発行は Heddleway の `heddleway` プラグインの `heddleway` スキルで行うので、両方を入れる。

- スキル: `skills/bm-next/SKILL.md`。スキーマの参照は `skills/bm-next/references/schema.md`(自動生成)
- スキル: `skills/file-import/SKILL.md`。フォルダにたまった過去のファイルを、一行の説明(Haiku のサブエージェントが中身を見て付ける)と取引先の関連づけつきで、作業のファイルにまとめて取り込む
- スキル: `skills/support/SKILL.md`。困ったときに、つながっているかを点検し、直らなければ状況をまとめてサポートにメールで送る(メールは `heddleway` プラグインの `mail` スキル)
- マーケットプレイス: リポジトリのルートの `.claude-plugin/marketplace.json`

## API を変えたとき

API(GraphQL スキーマ)を変える PR で、スキルも一緒に直す。

1. `frontend/apps/*/schema.graphql` を書き出し直したら、参照を作り直す: `python3 plugins/bm-next/tools/gen-reference.py`
2. 使い方が変わるところは `SKILL.md`(と `references/` の説明)を直す
3. `.claude-plugin/plugin.json` とルートの `.claude-plugin/marketplace.json` の `version` を上げる

CI(`plugin-test`)は、参照がスキーマと合っているか(`gen-reference.py --check`)と、スクリプトのテストを見る。

## 配布

- zip: `python3 plugins/bm-next/tools/build-zip.py` で `plugins/bm-next/dist/bm-next-<version>.zip` を作る。Claude の Plugins の Upload plugin で入れるか、ゲートウェイの管理画面「プラグインの配布」(`/admin/plugins`)に追加する
- マーケットプレイス: 公開リポジトリ `novshi-tech/bm-next-plugins` を追加して `bm-next` を入れる。GitHub を持っていない人も入れられ、自動の同期で新しい版が届く。中身は main にマージしたときに `.github/workflows/plugin-publish.yml` がこのディレクトリから写す(`.claude-plugin/`・`skills/`・`README.md` とルートの `marketplace.json`)。秘密や顧客のデータをスキルに書かない
- このリポジトリ(`novshi-tech/bm-next`)を追加しても入れられる(GitHub の連携と、このリポジトリへのアクセスが要る)

ゲートウェイには、サービス `bm-next`(`https://api.bm-next.ai`、ヘッダー `x-api-key` にビルメンNEXT の API キー)の設定が要る。

## 開発

```sh
python3 -m unittest discover -s plugins/bm-next/test
```
