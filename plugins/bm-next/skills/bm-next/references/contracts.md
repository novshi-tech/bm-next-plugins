# 契約と請求

取引先との契約(何を・いくらで・いつ請求するか)を台帳に置き、発生月ごとの請求を読む。受注(`SALES`、顧客に請求する)と発注(`PURCHASE`、協力会社から請求される)を同じ形で持つ。

- 読むには `works.contract.read`、作る・直すには `works.contract.write` のスコープが要る。金額が入るので、現場スタッフ(Field Worker)のロールには付かない。組み込みのオーナーには付く。
- 今は台帳と、台帳から組み立てた月の請求を読むところまで。月ごとの金額の調整、請求書の発行・番号・PDF、会計ソフトへの書き出しはまだない。

## 契約

```graphql
contracts(name, direction, partnerId, frequencies, statuses, from, limit) { results { id name direction status frequency partner { id name } } continuationToken }
contract(id: "...") { id name partnerId direction status frequency
  scheduleConstraint { startDate endDate months excludedPeriods { name startDate endDate } }
  spot { occurrences { id date } dueDate state }
  paymentTerms { closingDay paymentMonthOffset paymentDay } invoiceSeparately
  items { id name quantity unit unitAmount taxCategory fromMonth { year month } toMonth { year month } workIds } }
```

- `contracts` は `statuses` を省くと下書きと公開中、`frequencies` を省くと全部の頻度を返す(作業の `works` と違い、単発も入る)。名前順。
- 状態は作業と同じ(`DRAFT` → `PUBLISHED` → `ARCHIVED`、アーカイブから公開に戻せる)。**請求ができるのは公開中の契約だけ。** アーカイブすると、その契約の月の請求は全部消える(過去の月も)。
- 頻度(発生月)は `MONTHLY`(毎月。`months` を渡すとその月だけ)、`YEARLY`(`months` が必須)、`ONCE`(単発)。`DAILY` は使えない。`scheduleConstraint` の日・曜日・時間帯・祝日の指定は使えない(渡すとエラー)。期間(`startDate` / `endDate`)、臨時に休む期間(月の全部を覆う期間の月だけ請求しない)、何年おき(`byYears`)は作業と同じ。
- 支払条件 `paymentTerms { closingDay paymentMonthOffset paymentDay }`。`-1` が月末。20 日締め翌月末払いは `{ closingDay: 20, paymentMonthOffset: 1, paymentDay: -1 }`。省くと月末締め翌月末払い。日が月の日数より大きいと月末に寄せる(31 日締めの 2 月は 2 月末)。
- 請求項目 `items`: 品名・数量(小数 3 桁まで)・単位・単価(税抜、円の整数)・税率区分(`STANDARD10`、`REDUCED8`、`NON_TAXABLE`。省くと `STANDARD10`)・適用期間(`fromMonth` / `toMonth`、発生月で含む。省くと契約の期間ずっと)・リンクする作業(`workIds`)。
  - 単価の改定は、同じ品名の項目を 2 つ並べ、古い方に `toMonth`、新しい方に `fromMonth` を入れる。過去の月の請求は古い単価のまま組み立つ。
  - 作業に対応しない項目(建物管理費など)は `workIds` を空にする。
- 取引先の請求書を 1 枚にまとめたくない契約は `invoiceSeparately: true`。

### 作る・直す

```graphql
mutation { createContract(input: {
  name: "テストビル 清掃", partnerId: "...", direction: SALES, frequency: MONTHLY,
  scheduleConstraint: { startDate: "2026-04-01" },
  paymentTerms: { closingDay: 20, paymentMonthOffset: 1, paymentDay: -1 },
  items: [{ name: "日常清掃", quantity: 1, unit: "式", unitAmount: 80000, workIds: ["..."] },
          { name: "建物管理費", quantity: 1, unit: "式", unitAmount: 10000 }] }) { contract { id status } } }
mutation { updateContractStatus(input: { id: "...", status: PUBLISHED }) { contract { id status } } }
```

- `createContract` は下書きで作る。公開するまで請求はできない。取引先と、リンクする作業が組織にないとエラー。
- `updateContract(input: { id, ... })` は渡した項目だけ変える。**`items` を渡すと請求項目はその一覧で丸ごと置き換わる。** 直す項目には今の `id` を付け、`id` のない項目は新しく足す。一覧にない項目はなくなる。先に `contract(id:)` で今の項目を読んでから渡す。
- 向き(`direction`)と、単発・定期の切り替え(`frequency`)は下書きのうちだけ変えられる。
- 入力の誤りは `extensions.code` が `INVALID_CONTRACT` のエラーで、メッセージにどの項目が悪いかが入る。

### 単発の契約

1 回だけの請求(臨時の床洗浄など)は `frequency: ONCE` の契約にする。発生日の扱いはスポットの作業と同じ。

- 作るときの日程は `spot: { dates: [...], earliestDate, dueDate }`。発生日の決め直しは `scheduleSpotContract(input: { contractId, occurrences: [{ id, date }, { date }] })` で、入力の形と置き換えの決まりは `scheduleSpotWork` と同じ(渡した一覧で置き換わり、`[]` で未定に戻る。動かす日には今の `id` を付ける)。
- 発生日のある月にだけ請求ができる。発生日が何日もあっても、その月の請求は 1 つ(請求項目を 1 回分)。
- `spotContracts(state: UNSCHEDULED | SCHEDULED | DONE, limit)` で、発生日未定・予定あり・過ぎたものを引く(過ぎたものは新しい順に `limit` 件、既定 50)。

## 月の請求

月の請求は、発生月ごとに契約と、リンクした作業の実施予定から組み立てる。

1. その月の請求を作る: `createBillingMonth(input: { year: 2026, month: 12 })`。作ったあと、公開中の契約の分を裏で組み立てる(`billingMonth(month: { year: 2026, month: 12 }) { status }` が `INITIALIZED` になったら揃っている)。作っていない月の `billings` は空。
2. 読む: `billings(month: { year: 2026, month: 12 }, direction: SALES)`。1 枚の請求書にまとめる候補(取引先・向き・発生月・締め日・支払期日が同じで、`invoiceSeparately` でない契約)ごとに返す。

```graphql
billings(month: { year: 2026, month: 12 }, direction: SALES) {
  partner { id name } closingDate dueDate net tax total
  taxTotals { taxCategory ratePercent net tax }
  billings { id contractName periodFrom periodTo
    lines { name quantity unit unitAmount amount taxCategory }
    executions { workId executionScheduleId date } } }
billing(id: "2026-12-<契約 ID>") { ... }
```

- 請求の ID は `{yyyy-MM}-{契約 ID}`。
- 対象期間は締め日で決まる(20 日締めの 12 月なら 11/21〜12/20)。支払期日は締め日の月から `paymentMonthOffset` か月あとの `paymentDay`。
- `executions` は、リンクした作業の、対象期間に入る実施予定(日付の決まらない月次の予定は発生月のもの)。請求の根拠を見せるのに使う。作業の実施月がなければ作る。
- 金額は明細ごとに `数量 × 単価` を円に切り捨て、消費税は税率区分ごとに合計してから 1 回だけ切り捨てる。まとめる候補(`BillingGroup`)の税は、まとめた明細の合計から計算し直す。
- 契約や作業を直すと、請求は自動で組み立て直される(少し遅れる)。

## 契約のない作業

`worksWithoutContract(direction: SALES)` は、取引先がある(受注なら依頼元、発注なら実施する取引先)下書き・公開中の作業のうち、同じ向きの下書き・公開中の契約のどの項目にもリンクされていないものを返す。台帳を作るときの漏れの確認に使う。`works.work.read` も要る。
