# タグ(作業・実施・請求・契約)

タグのキー(`workTagKey`)は組織で決めた項目(「担当エリア」「報告書」「入金」など)。キーごとに**付ける先**が決まっていて、作ったあとは変えられない。

| 付ける先 `target` | 何に付くか | 値の持ち方 |
|---|---|---|
| `WORK`(既定) | 作業 | 作業の `tags`。作業の設定で付ける |
| `EXECUTION` | 作業の実施(1 回ごと) | 作業で「実施で追跡する項目」に選び、実施ごとに値を変える |
| `BILLING` | 月ごとの請求(契約 × 発生月) | 契約で「請求で追跡する項目」に選び、月ごとに値を変える |
| `CONTRACT` | 契約 | 契約の `tags`。作業のタグと同じ形 |

前からあるキーはすべて `WORK`。値の種類 `valueType` は `ENUM`(選択式)・`TEXT`(自由入力)・`LOCATION`(場所、`WORK` だけ)。

## キーを作る

```graphql
mutation($input: CreateWorkTagKeyInput!) {
  createWorkTagKey(input: $input) { workTagKey { id key displayName target valueType allowedValues { id value displayName } } }
}
```

```json
{"input": {"key": "payment", "displayName": "入金", "valueType": "ENUM", "target": "BILLING",
  "allowedValues": [{"value": "unconfirmed", "displayName": "未確認"}, {"value": "confirmed", "displayName": "確認済み"}]}}
```

- 追跡する項目(`EXECUTION`・`BILLING`)は、**最初の選択肢が値を付ける前の値**になる。「未確認」「未提出」のような、まだ済んでいない状態を最初に置く。並べ替えは `updateWorkTagKey` の `allowedValues` に新しい順で渡す(`id` を付けて)。
- 自由入力のキーは、値を付ける前は空。
- `workTagKeys` は付ける先を問わず全部返す。`target` を選んで手元で分ける。

## 追跡する項目を決める(宣言)

- 実施: `updateWork(input: { id, executionTagKeyIds: ["キーの ID", ...] })`。読むのは `work { executionTagKeyIds }`。
- 請求: `updateContract(input: { id, billingTagKeyIds: [...] })`。読むのは `contract { billingTagKeyIds }`。
- どちらも**渡した一覧で丸ごと置き換わる**。足すときは今の一覧を読んでから足す。並びが画面の項目の並びになる。
- 付ける先が違うキー、アーカイブしたキーは選べない(`INVALID_WORK_TAG_KEY` などのエラー)。20 個まで。
- 項目を外しても、付けた値と記録は残る(戻せば出てくる)。
- 契約のタグは `updateContract(input: { id, tags: [{ tagKeyId, value }] })`(付ける先 `CONTRACT` のキーだけ。渡した一覧で丸ごと置き換わる)。

## 値を読む

実施と請求の `tags` は、宣言の順に**すべての項目と今の値**を返す(まだ値を付けていない項目は最初の選択肢か空)。

```graphql
query($y: Int!, $m: Int!, $id: String!) {
  executionMonth(year: $y, month: $m) {
    executionSchedule(scheduleId: $id) {
      id workId
      tags { key { id key displayName } value { value } }
    }
  }
}
```

```graphql
query($month: YearMonthInput!) {
  billings(month: $month) {
    partnerId
    billings { id contractId contractName yearMonth { year month } tags { key { key displayName } value { value } } }
  }
}
```

- 一覧(`executionMonth { executionSchedules }`、`monthlyWorkStatus`、`billings`)の値は、月の文書の写し。値を変えた直後は数秒遅れて変わる。変えた直後の値はミューテーションの返り値で見る。
- `billing(id: "2026-12-契約の ID")` で 1 件だけ読める。

## 値を変える

```graphql
mutation($input: SetExecutionTagValuesInput!) {
  setExecutionTagValues(input: $input) {
    tags { key { key } value { value } }
    tagAssignment { version }
  }
}
```

```json
{"input": {"workId": "作業の ID", "month": {"year": 2026, "month": 12}, "executionScheduleId": "実施の ID",
  "values": [{"tagKeyId": "キーの ID", "value": "submitted"}]}}
```

請求は `setBillingTagValues(input: { contractId, month: { year, month }, values: [...] })`。

- `month` は実施・請求の月(実施なら `executionMonth` で読んだ月)。
- `values` に渡した項目だけが変わる(ほかの項目はそのまま)。選択式は選択肢の `value`、自由入力は 200 文字まで(前後の空白は落ちる)。
- 宣言していない項目、アーカイブしたキー・選択肢には付けられない。
- **請求書に入った月(発行・受け取りを記録した請求)の値も変えられる。** 金額は変わらない。
- scope: 実施は `works.schedule.adjust`、請求は `works.contract.write`。
- 同時に同じ実施・請求を変えても、片方の変更が消えることはない(サーバーが読み直して重ねる)。

## 変えた記録を読む

`tagAssignment { values { tagKeyId value setAt setBy { memberId apiKeyId member { name } } source } history { tagKeyId from to setAt setBy { ... } source } }`。実施と請求のどちらにもある(請求は `works.contract.read` が要る)。一度も値を変えていなければ `null`。

- `source`: `SCREEN`(画面)・`API`(API キー経由。Claude から変えたものはこれ)・`VISIT`(打刻。まだ使っていない)。
- `setBy.memberId` はキーの持ち主のメンバー、`apiKeyId` は使った API キー。
- 記録は新しい 200 件まで残る。

## 例: 入金と会計への連携を請求で追う

1. キーを作る(付ける先 `BILLING`):「入金」(`unconfirmed` 未確認 → `confirmed` 確認済み)、「会計連携」(`pending` 未連携 → `synced` 連携済み)。
2. 追う契約に宣言する: `updateContract(input: { id, billingTagKeyIds: [入金, 会計連携] })`。契約が多いときは、対象の契約を一覧にしてユーザーに確かめてから 1 件ずつ。
3. 入金を確かめたら、その月の請求に付ける: `setBillingTagValues(input: { contractId, month, values: [{ tagKeyId: 入金, value: "confirmed" }] })`。
   - 銀行の明細や会計ソフトの入金と突き合わせるときは、請求書の記録(`invoices`。合計 `total`)と明細を照らし、合った請求だけを付ける。合わないものはユーザーに見せて止まる。
   - 1 枚の請求書に何件もの請求が入っているときは、請求書(`invoice(id:)`)の `billings { contractId yearMonth { year month } }` をたどり、入っている請求それぞれに同じ値を付ける。
4. 会計ソフトに連携したら、連携した請求に `会計連携: synced` を付ける。
5. 残りを探す: `billings(month:)` を読み、`tags` の値が `unconfirmed` の請求を並べる。

実施の例:「報告書」(`waiting` 未提出 → `submitted` 提出済み、付ける先 `EXECUTION`)を作業の `executionTagKeyIds` に入れ、報告書が届いた実施に `setExecutionTagValues` で `submitted` を付ける。
