# タグ(作業・実施・請求・契約)

タグのキー(`workTagKey`)は組織で決めた項目(「担当エリア」「報告書」「入金」など)。キーごとに**付ける先**が決まっていて、作ったあとは変えられない。

| 付ける先 `target` | 何に付くか | 値の持ち方 |
|---|---|---|
| `WORK`(既定) | 作業 | 作業の `tags`。作業の設定で付ける |
| `EXECUTION` | 作業の実施(1 回ごと) | 作業で「実施のステータス項目」に選び、実施ごとに値を変える |
| `BILLING` | 月ごとの請求(契約 × 発生月) | 契約で「請求のステータス項目」に選び、月ごとに値を変える |
| `CONTRACT` | 契約 | 契約の `tags`。作業のタグと同じ形 |

前からあるキーはすべて `WORK`。値の種類 `valueType` は `ENUM`(選択式)・`TEXT`(自由入力)・`LOCATION`(場所、`WORK` だけ)。

## キーを作る

```graphql
mutation($input: CreateWorkTagKeyInput!) {
  createWorkTagKey(input: $input) { workTagKey { id key displayName target valueType allowedValues { id value displayName } } }
}
```

```json
{"input": {"displayName": "入金", "valueType": "ENUM", "target": "BILLING",
  "allowedValues": [{"displayName": "未確認"}, {"displayName": "確認済み"}]}}
```

- **表示名だけで作る。** キーの `key` と選択肢の `value` はサーバーが自動で振る(ID と同じ文字列)。画面にも表示されないので、ユーザーには表示名で話す。
- 値を付ける・条件にするときは、表示名から選択肢を探し、読み取った `value` を渡す。前からあるキーの `value` は `unconfirmed` のような文字列のことがあるので、推測せずに `workTagKeys { results { id displayName target allowedValues { value displayName isRetired } } }` で読む。この文書の例の `submitted` や `confirmed` も、実際には読み取った `value` に置き換える。
- 表示名は、同じ付ける先の使用中のキーの間と、同じキーの使用中の選択肢の間で重複できない(前後の空白は除いて比べる。`INVALID_WORK_TAG_KEY`)。
- 選択肢の名前を変えるときは `updateWorkTagKey` の `allowedValues` に `id` と新しい `displayName` を渡す。付けた値はそのまま引き継がれる。`value` はあとから変えられない(省くと今のまま)。`allowedValues` は丸ごと渡す(渡さなかった選択肢はアーカイブされる)。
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

- `source`: `SCREEN`(画面)・`API`(API キー経由。Claude から変えたものはこれ)・`VISIT`(終了の打刻で入った値。下の「打刻の終了で値を入れる」)。
- `setBy.memberId` はキーの持ち主のメンバー、`apiKeyId` は使った API キー。打刻で入った値は `setBy { performer { worker { id type } displayName } workVisitId }` に終了を打刻した実施者と訪問が入る(協力会社の作業者のときは `memberId` が空で `member` は `null`)。
- 記録は新しい 200 件まで残る。

## 打刻の終了で値を入れる

実施の選択式のキー(`target: EXECUTION`、`valueType: ENUM`)には、**打刻の終了で入れる値** `valueOnVisitEnd` を 1 つ設定できる。その項目を「実施のステータス項目」にしている作業の実施に終了の打刻が入ると、その値が入る。打刻を使っている組織では「実施した」を人が付けなくてよい。

```json
{"input": {"id": "キーの ID", "valueOnVisitEnd": "「実施した」の value"}}
```

- 先に `createWorkTagKey` で「実施」(`EXECUTION`、選択肢は「未実施」「実施した」)を作り、返ってきた「実施した」の `value` を、続けて `updateWorkTagKey` に渡す。

- 値は選択肢の `value` で渡し、読むときも `workTagKey { valueOnVisitEnd }` で `value` が返る。
- 変えるときも同じ `updateWorkTagKey`。外す: `valueOnVisitEnd: ""`。省くと今のまま。
- 設定できるのは実施の選択式のキーだけ。選択肢にない値、作業・請求・契約のキー、自由入力のキーは `INVALID_WORK_TAG_KEY`。
- 設定に選んでいる選択肢を `allowedValues` から外すときは、同じ `updateWorkTagKey` で `valueOnVisitEnd` を変えるか `""` で外す(外さないとエラー)。
- 入るのは、**その実施でその項目の値をまだだれも変えていないとき**だけ。人や Claude が一度でも変えた値(最初の値に戻したものも)は打刻で上書きしない。
- 何人かが同じ実施を打刻したとき・1 人が何回か打刻したときは、最初に届いた終了で入る。同じ打刻が何度届いても 1 回分。
- 打刻を取り消しても・時刻を直しても、入った値は戻らない。戻すときは人か Claude が `setExecutionTagValues` で直す。
- 入るのは打刻が届いて数秒後(サーバーの裏側で入る)。設定より前に終わった打刻には入らない(打刻を作り直したときは、その時点の設定で入ることがある)。
- 打刻で入った値は、記録の `source` が `VISIT`。画面では「打刻で入力」と出る。

## 例: 入金と会計への連携を請求で追う

1. キーを作る(付ける先 `BILLING`):「入金」(未確認 → 確認済み)、「会計連携」(未連携 → 連携済み)。
2. 追う契約に宣言する: `updateContract(input: { id, billingTagKeyIds: [入金, 会計連携] })`。契約が多いときは、対象の契約を一覧にしてユーザーに確かめてから 1 件ずつ。
3. 入金を確かめたら、その月の請求に付ける: `setBillingTagValues(input: { contractId, month, values: [{ tagKeyId: 入金, value: 「確認済み」の value }] })`。
   - 銀行の明細や会計ソフトの入金と突き合わせるときは、請求書の記録(`invoices`。合計 `total`)と明細を照らし、合った請求だけを付ける。合わないものはユーザーに見せて止まる。
   - 1 枚の請求書に何件もの請求が入っているときは、請求書(`invoice(id:)`)の `billings { contractId yearMonth { year month } }` をたどり、入っている請求それぞれに同じ値を付ける。
4. 会計ソフトに連携したら、連携した請求に 「会計連携」の「連携済み」を付ける。
5. 残りを探す: `billings(month:)` を読み、`tags` の値が「未確認」の `value` の請求を並べる。

実施の例:「報告書」(未提出 → 提出済み、付ける先 `EXECUTION`)を作業の `executionTagKeyIds` に入れ、報告書が届いた実施に `setExecutionTagValues` で「提出済み」の `value` を付ける。

## ビュー(実施・請求の一覧を名前で引く)

ビューは保存フィルター(`savedWorkFilter`)に、実施・請求のタグの値の条件・一覧に出す項目(画面では「タグ表示」)・分け方(画面では「グループ化」)を足したもの。ビューが見るのは表示中の月(実施月・請求の発生月)だけ。前の月にさかのぼる期間はない。画面では月の予定と請求の一覧の上のドロップダウンで切り替える。人と同じ名前で話すために、Claude もビューを名前で引く。

| 対象 `target` | 一覧 | 読む scope |
|---|---|---|
| `EXECUTION_SCHEDULE` | 月の予定(実施) | `works.schedule.read` |
| `BILLING` | 月の請求 | `works.contract.read` |
| `WORK_LEDGER` | 作業台帳(ビューの設定はなく、条件だけ) | `works.work.read` |

### 読む

```graphql
query {
  savedWorkFilters(target: EXECUTION_SCHEDULE) {
    id name target
    conditions { frequencies isFulfilled tagValues { tagKeyId value } derivedTagValues { tagKeyId value } isInvoiced direction hasContractor }
    display { itemKeys { tagKeyId system tagKey { displayName } } groupByKey { tagKeyId system } valueColors { tagKeyId system value color } }
  }
}
```

- 数: `savedWorkFilterCounts(month: { year, month }, target: EXECUTION_SCHEDULE)` → `[{ savedWorkFilter { id name } count }]`。`target` を省くと、読める対象(予定・請求)のビューを全部返す。
- 当てはまる実施: `savedWorkFilterExecutionSchedules(id, month, workName, limit)`。その月の実施を、日付・作業名の順に返す(`tags` も読める)。
- 当てはまる請求: `savedWorkFilterBillings(id, month, limit)`。その発生月の請求を、契約名の順に返す。
- `limit` は既定 500、1000 まで。数より少なく返ったら `limit` を上げる。
- 「報告書待ちを見せて」のように名前で言われたら、`savedWorkFilters` で名前から ID を引き、表示中の月(言われなければ今月)で一覧を読む。何か月分かを頼まれたら、月ごとに読んで、月を分けて見せる。
- 一覧と数は月の文書の写しから作るので、値を変えた直後は数秒遅れて変わる。

### 条件と表示

- `derivedTagValues`: 実施(対象が予定)・請求(対象が請求)のタグの値。同じ `tagKeyId` の値を複数並べると、どれかに当てはまるもの。キーが違えば、すべてに当てはまるもの。値を付けていない項目は最初の選択肢として当てる。その項目を追跡していない実施・請求は当てはまらない。
- `isFulfilled`(予定だけ): 割当が埋まっているか。`isInvoiced`・`direction`(請求だけ): 請求書を発行(発注なら受け取りを記録)したか、受注 `SALES`・発注 `PURCHASE` のどちらか。
- `hasContractor`(予定だけ): 協力会社に任せている作業か(作業の `contractorPartner` があるか)。会社ごとの条件はない。会社ごとに見るときは `CONTRACTOR` で分ける。
- `frequencies`・`tagValues`(作業のタグ。請求では契約のタグ)は作業・契約で絞る。`tagValues` も、同じキーの値はどれか、キーどうしはすべて。`workName` は保存しない(画面のその場の絞り込み)。
- `display.itemKeys`: 予定表のカードや一覧の 1 行に出す項目。3 つまで、同じものは 1 回。1 つは `tagKeyId`(対象と同じ付ける先のキー)か `system`(予定は `FULFILLED` 割当・`CLIENT` 顧客・`CONTRACTOR` 協力会社、請求は `INVOICED` 請求書)のどちらか。顧客・協力会社の値は取引先の名前で、設定のない作業では出ない。
- `display.groupByKey`: 分け方。項目と同じ形で 1 つ。値ごとに見出しで分かれる。`CLIENT`・`CONTRACTOR` で分けると、設定のない作業は最後の「なし」にまとまる。
- `display.valueColors`: 値ごとの色。`{ tagKeyId か system, value, color }` の並びで、`color` は `RED`・`YELLOW`・`GREEN`・`BLUE`・`GRAY`。色を設定した値は、予定表・一覧でその色で塗って表示される。設定できるのは `itemKeys` にある項目のうち、選択式のタグ(`value` は選択肢の `value`)と、`FULFILLED`(`unfulfilled` 不足・`fulfilled` 充足・`notRequired` 不要)・`INVOICED`(`notInvoiced` 未発行・`invoiced` 発行済み)。同じ値には 1 色。
- 予定のビューは、`groupByKey` があれば値ごとに分けた一覧、なければ予定表で出る(項目はカードに並ぶ)。請求のビューはいつも一覧。
- 保存せずに同じ条件で予定を引くときは `executionMonth(year, month) { executionSchedules(derivedTagValues, hasContractor, isFulfilled, tagValues, ...) }`。当て方はビューと同じ。
- 実施の顧客・協力会社は `ExecutionSchedule` の `clientPartner { id name }`・`contractorPartner { id name }`(scope は `works.partner.read`)。

### 作る・直す

```graphql
mutation($input: CreateSavedWorkFilterInput!) {
  createSavedWorkFilter(input: $input) { savedWorkFilter { id name } }
}
```

```json
{"input": {"name": "報告書待ち", "target": "EXECUTION_SCHEDULE",
  "conditions": {"derivedTagValues": [{"tagKeyId": "報告書のキーの ID", "value": "「未提出」の value"}]},
  "display": {"itemKeys": [{"tagKeyId": "報告書のキーの ID"}, {"system": "FULFILLED"}],
    "valueColors": [{"tagKeyId": "報告書のキーの ID", "value": "「未提出」の value", "color": "RED"}],
    "groupByKey": {"tagKeyId": "報告書のキーの ID"}}}}
```

```json
{"input": {"name": "未請求", "target": "BILLING",
  "conditions": {"isInvoiced": false, "direction": "SALES"},
  "display": {"itemKeys": [{"system": "INVOICED"}, {"tagKeyId": "入金のキーの ID"}]}}}
```

- 直すのは `updateSavedWorkFilter(input: { id, name, conditions, display })`。`conditions` を渡すと**条件は丸ごと置き換わる**。今の条件を読んでから直す。`display` を省くと表示はそのまま。`display` を渡すと `itemKeys` と `groupByKey` は丸ごと置き換わるので、色だけを変えるときも今の値を読んで一緒に渡す。`display` の中の `valueColors` を省くと、`itemKeys` に残る項目の色はそのまま。渡すと丸ごと置き換わり、`[]` ですべて解除する。消すのは `deleteSavedWorkFilter(input: { id })`。
- scope: 作る・直す・消すは `works.saved-filter.write`(対象を問わず)。
- 名前は対象ごとに 1 つ(`DUPLICATE_SAVED_FILTER_NAME`)。条件の誤りは `INVALID_SAVED_FILTER_CONDITIONS`、表示の誤りは `INVALID_SAVED_FILTER_DISPLAY`。同時に直されて読み直しても重ねられなかったときは `SAVED_FILTER_CONFLICT`(読み直してやり直す)。
- 導入のときは、その会社で追う項目(報告書・入金など)を聞いてから、最初のビューを作る。作る前に、名前・条件・出す項目をユーザーに見せて確かめる。
