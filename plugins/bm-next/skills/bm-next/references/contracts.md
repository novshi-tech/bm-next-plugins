# 契約と請求

取引先との契約(何を・いくらで・いつ請求するか)を台帳に置き、発生月ごとの請求を読む。受注(`SALES`、顧客に請求する)と発注(`PURCHASE`、協力会社から請求される)を同じ形で持つ。

- 読むには `works.contract.read`、作る・直すには `works.contract.write` のスコープが要る。金額が入るので、現場スタッフ(Field Worker)のロールには付かない。組み込みのオーナーには付く。
- 台帳、台帳から組み立てた月の請求、その月の調整、請求書(受注)の発行・出し直し・取り消しと番号・ファイル、受け取った請求書(発注)の記録、請求書の記録の検索とまとめての取り出し、契約に関連づける見積書・契約書がある。
- 作業アプリの画面(メニューの「契約」)では、月の請求・契約台帳・契約の詳細を見て、発生する月・期間・支払条件・請求項目・状態を少し直せる。発注の「請求」では、受け取った請求書を記録した束に、受け取った日・書かれた金額と組み立てた金額との差が出る。明細を一から組み立てる・請求書を発行する・受け取った請求書を記録する・調整を置くのは Claude が API で行う。支払の実行・消込、入金の管理、会計ソフトへの書き出しはまだない。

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
- 状態は作業と同じ(`DRAFT` → `PUBLISHED` → `ARCHIVED`、アーカイブから公開に戻せる)。**請求ができるのは公開中の契約だけ。** アーカイブすると、その契約の、まだ請求書に入っていない月の請求は消える(過去の月も)。請求書に入った月の請求は、発行した時点のまま残る。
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

### 見積書・契約書(見積から受注まで)

見積書・契約書・注文書は、作業のファイル([work-files.md](work-files.md))として契約に関連づける(`targetType: CONTRACT`)。見積の段階から契約を作っておき、受注したら公開する。

1. 見積を出すとき: 契約を**下書き**で作り(`createContract`。取引先・品名・数量・単価・支払条件を見積の内容で入れる)、見積書をその契約に関連づけて上げる(`uploadWorkFile(input: { ..., relations: [{ targetType: CONTRACT, contractId: "..." }] })`)。下書きの契約は請求を作らない。見積中・提出済み・失注のような進み具合は、契約のタグ(付ける先 `CONTRACT` のキー、[tags.md](tags.md))で表せる。そのキーがない組織では、下書きの契約がどの段階かはユーザーに確かめる。
2. 受注したら: 見積の内容から変わったところを `updateContract` で直し、契約書・注文書も同じ契約に関連づける。作業(スポットを含む)を作り、請求項目の `workIds` にリンクしてから、契約を公開する(`updateContractStatus(PUBLISHED)`)。スポットの作業にも同じ見積書を関連づけてよい(現場で見られる)。
3. 失注したら: 契約は下書きのままか、アーカイブする(見積書は契約に残る)。

- 契約の見積書を引く: `workFiles(target: { targetType: CONTRACT, contractId: "..." }) { id fileName description uploadedAt contentUrl }`。契約への関連づけと契約で引くには、ファイルのスコープに加えて `works.contract.read` が要る。
- 前は見積書を取引先(`targetType: PARTNER`)に関連づけていた。取引先に関連づけてある見積書はそのまま読める。「○○さんのスポット、受注した」と言われて契約がまだないときは、取引先の見積書(`workFiles(target: { targetType: PARTNER, partnerId })`)を探し、どれかをユーザーに確かめてから、契約を作って同じファイルを契約に関連づける(`relateWorkFile`)。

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
  partner { id name } closingDate dueDate net tax total invoice { invoiceId number version }
  taxTotals { taxCategory ratePercent net tax }
  billings { id contractName periodFrom periodTo skipped invoice { invoiceId number version }
    lines { itemId name quantity unit unitAmount amount taxCategory note }
    executions { workId executionScheduleId date } } }
billing(id: "2026-12-<契約 ID>") { ... }
contract(id: "...") { billings { id yearMonth { year month } total skipped invoice { number version } } }
```

- 請求の ID は `{yyyy-MM}-{契約 ID}`。1 つの契約の月ごとの請求は `contract { billings }` で、作られている請求月の分が発生月の新しい順に出る。
- 対象期間は締め日で決まる(20 日締めの 12 月なら 11/21〜12/20)。支払期日は締め日の月から `paymentMonthOffset` か月あとの `paymentDay`。
- `executions` は、リンクした作業の、対象期間に入る実施予定(日付の決まらない月次の予定は発生月のもの)。請求の根拠を見せるのに使う。作業の実施月がなければ作る。
- 金額は明細ごとに `数量 × 単価` を円に切り捨て、消費税は税率区分ごとに合計してから 1 回だけ切り捨てる。まとめる候補(`BillingGroup`)の税は、まとめた明細の合計から計算し直す。
- 契約や作業を直すと、まだ請求書に入っていない月の請求は自動で組み立て直される(少し遅れる)。**請求書に入った月の請求は、発行した時点の明細と金額のまま変わらない。**
- `invoice { invoiceId number version state }` がある請求は請求書に入っている。束は、発行済みなら請求書ごと(`invoice` が付く)、まだなら 1 枚にまとめる候補ごとに返る。
- `skipped: true` の請求は、その月の調整で見送ったもの。明細が空で、1 つずつ別の束になり、請求書にまとめられない。

## その月の調整

その月だけ金額を変えるときは、契約を直さずに調整を置く。契約 × 発生月ごとに 1 つ。

```graphql
mutation { setBillingAdjustment(input: {
  contractId: "...", month: { year: 2026, month: 12 },
  itemOverrides: [{ itemId: "<契約の項目の id>", unitAmount: 70000, note: "年末の休みの分を引く" }],
  addedItems: [{ name: "臨時の床洗浄", quantity: 1, unit: "式", unitAmount: 20000 }],
  removedItemIds: ["<契約の項目の id>"] }) {
  adjustment { id } billing { id total lines { itemId name quantity unitAmount amount note } } } }
mutation { deleteBillingAdjustment(input: { contractId: "...", month: { year: 2026, month: 12 } }) { billing { id total } } }
billingAdjustment(contractId: "...", month: { year: 2026, month: 12 }) { skipped itemOverrides { itemId quantity unitAmount note } addedItems { id name quantity unit unitAmount taxCategory } removedItemIds updatedAt }
```

- **`setBillingAdjustment` は渡した中身で丸ごと置き換わる。** 省いた項目は空になる。足すときは先に `billingAdjustment` を読み、今の中身に加えて渡す。その月だけの明細(`addedItems`)を直すときは今の `id` を付ける。
- `itemOverrides` は、その月に請求する契約の項目の数量(`quantity`)か単価(`unitAmount`)を上書きする。変えないほうは省く。`note` は社内のメモで、請求の明細の `note` に出る。
- `addedItems` は契約の請求項目と同じ形だが、適用期間(`fromMonth` / `toMonth`)と作業へのリンク(`workIds`)は渡せない。
- `removedItemIds` の項目はその月は請求しない(その項目にリンクした作業の実施も、その月の請求の `executions` から外れる)。
- `skipped: true` で、その月の請求を見送る。
- 契約がその月に発生しないとき(期間の外、発生月でない)は `INVALID_CONTRACT`。
- まだ請求書に入っていない月なら、結果の `billing` が調整をあてた請求になる。**請求書に入った月は、調整を直しても請求は変わらない**(`billing` は発行した時点のまま)。請求書に写すには、出し直しで `recalculate: true` にする。

## 請求書(受注)

請求書は、同じ取引先の受注の請求(契約 × 発生月)を 1 つ以上まとめて発行する。発行した時点の明細・金額・消費税が写って固まり、版つきで残る。帳票(PDF など)は Claude がその会社の書式で作り、発行の操作で一緒に渡す。

### 発行の流れ

1. 請求を読む: `billings(month:, direction: SALES)` で、`invoice` のない束(1 枚にまとめる候補)を見る。直すところがあれば、その月の調整を置いて読み直す。何か月分かをまとめるときは、それぞれの月の請求を集める。
2. 番号を見る: `nextInvoiceNumber { sequence number }`。`sequence` が次の連番。番号の書式(`2026-0042` のような接頭辞や年度)は請求書を作る側で決める。読んだだけでは採らない。
3. 帳票を作る: 明細・合計・税率ごとの消費税(`taxTotals`)・支払期日・番号で、その会社の書式の請求書を作る。**消費税は、まとめる請求の明細を税率ごとに合計してから 1 回だけ切り捨てる**(束の `taxTotals` がその値。違う束や別の月を合わせるときは、明細を合計し直す)。
4. 人に確かめてもらう: 宛先・明細・金額・番号・発行日・支払期日を見せる。
5. 発行でファイルと一緒に記録する:

```graphql
mutation($i: IssueInvoiceInput!) { issueInvoice(input: $i) {
  invoice { id number version state total taxTotals { taxCategory ratePercent net tax } file { fileName size } } } }
```

```json
{ "i": { "billingIds": ["2026-12-<契約 ID>", "2026-12-<契約 ID>"], "number": "2026-0042",
         "issuedOn": "2026-12-25", "file": { "fileBase64": "...", "fileName": "請求書_2026-0042.pdf" } } }
```

- `billingIds` は同じ取引先の受注の請求で、まだ請求書に入っていない・見送っていないもの。違う取引先、発注、発行済み、見送り、知らない ID は `INVALID_INVOICE`。**発行済みの請求は二重に発行できない**(メッセージにどの請求書に入っているかが出る)。
- `number` を省くと、次の連番(`nextInvoiceNumber` の `number`)がそのまま番号になる。**`DUPLICATE_INVOICE_NUMBER` が返ったら、その間に同じ番号で発行されている。** もう一度 `nextInvoiceNumber` を読み、番号を直して帳票を作り直してから発行する。
- 同じ組織の発行は 1 つずつ通る。**`INVOICE_NUMBERING_CONFLICT` が返ったら、ほかの発行と重なっていて、何も書かれていない。** 少し待って `nextInvoiceNumber` を読み直し、番号が変わっていたら帳票を作り直してから発行し直す(黙って別の番号で出し直さない)。
- `issuedOn` を省くと今日。`dueDate` を省くと、まとめた請求の中でいちばん遅い支払期日。請求書の締め日は、まとめた請求の中でいちばん遅い締め日。
- `file` は 10MB まで(base64、data URL も可)。HTML・SVG・スクリプトは受け付けない。紙で作ったときは省いてよい。base64 は大きいので、作業のファイルと同じく変数のファイル(`--vars @file`)で渡す([work-files.md](work-files.md) の「上げる」)。
- 発行すると、まとめた請求に `invoice` が付き、明細と金額が固まる。契約を直してもアーカイブしても変わらない。

### 出し直す・取り消す

```graphql
mutation { reissueInvoice(input: { invoiceId: "...", file: { fileBase64: "...", fileName: "請求書_2026-0042.pdf" } }) { invoice { id version } } }
mutation { reissueInvoice(input: { invoiceId: "...", recalculate: true, issuedOn: "2026-12-26" }) { invoice { id version total } } }
mutation { cancelInvoice(input: { invoiceId: "..." }) { invoice { id version state } } }
```

- 出し直すと版(`version`)が上がり、前の版は `history` に残る。渡した `issuedOn`・`dueDate`・`file` だけが変わる。番号とまとめた請求は変わらない。あとからファイルを付けるのも出し直しで行う。
- `recalculate: true` で、まとめた請求の明細と金額を、今の契約とその月の調整から写し直す(金額を直すときは、先に調整を置いてから)。契約がその月に請求しなくなっていると(アーカイブした、期間の外)`INVALID_INVOICE`。そのときは `recalculate` なしで出し直すか、取り消す。
- 取り消すと、取り消しの版として残る(記録は消えない。消す操作はない)。まとめていた請求は `invoice` が外れて、また発行できるようになり、今の契約と調整で組み立て直される(アーカイブした契約の月は消える)。取り消した請求書は出し直せない。
- 発行が途中で止まって(障害)、まとめた請求の一部に `invoice` が付いていないときは、`recalculate: true` で出し直してそろえるか、取り消す。`recalculate` なしの出し直しは、メッセージでそれを案内して何も書かない。
- まとめる請求の組み合わせを変えるときは、取り消してから発行し直す。取り消した番号は使えないので、新しい番号で発行する。
- **出し直し・取り消しは、取引先に渡した請求書を変えることになる。実行する前に、対象の請求書と変える内容をユーザーに確かめる。**

## 受け取った請求書(発注)

発注の契約(協力会社に頼んだ仕事)で協力会社から届いた請求書は、同じ請求書の記録(`Invoice`)に「受け取った請求書」として残す。契約から組み立てた明細と金額の写しと、請求書に書かれた金額を並べて持つので、差が記録から分かる。番号は相手の番号で、自組織の連番(`nextInvoiceNumber`)は使わない。

### 記録の流れ

1. 届いた請求書のファイル(メールの添付の PDF、紙の写真など)を読み、取引先・相手の番号・請求書の日付・明細・税率ごとの金額(税抜)と消費税・合計・支払期日を書き出す。
2. 発注の請求と突き合わせる: `billings(month:, direction: PURCHASE)` で、同じ取引先の `invoice` のない束を見る。何か月分かがまとめて請求されていれば、それぞれの月の請求を集める。請求書の明細がどの請求(契約 × 発生月)にあたるかを決める。
3. 差をユーザーに見せて確かめる: 束の `taxTotals`(組み立てた金額)と請求書の金額を税率ごとに並べ、差と、その理由の見当(回数の違い、臨時の作業、単価の改定の漏れなど)を見せる。契約やその月の調整の直しが要るなら、記録の前に調整を置いて読み直す(`setBillingAdjustment`)。差があるまま記録してもよい(差は記録に残る)。
4. 記録する:

```graphql
mutation($i: RecordReceivedInvoiceInput!) { recordReceivedInvoice(input: $i) {
  invoice { id number version receivedOn issuedOn total statedTotal difference { net tax total isZero taxTotals { taxCategory net tax } } file { fileName size } } } }
```

```json
{ "i": { "billingIds": ["2026-12-<契約 ID>"], "number": "TT-2381", "receivedOn": "2027-01-05", "issuedOn": "2026-12-31",
         "statedTaxTotals": [{ "taxCategory": "STANDARD10", "net": 31000, "tax": 3100 }],
         "file": { "fileBase64": "...", "fileName": "請求書_TT-2381.pdf" } } }
```

- `billingIds` は同じ取引先の発注の請求で、まだ請求書に入っていない・見送っていないもの。受注、記録済み、見送り、知らない ID は `INVALID_INVOICE`。
- `number` は相手の番号(必須)。**同じ取引先で、取り消していない記録に同じ番号があると `DUPLICATE_INVOICE_NUMBER`**(メッセージに記録の ID が出る)。同じ請求書を二重に記録していないかを確かめる。
- `statedTaxTotals` は請求書に書かれた税率の区分ごとの税抜の金額と消費税(区分ごとに 1 つ)。税込の合計しか書かれていない請求書は、ユーザーに税率を確かめてから分ける。
- `receivedOn` は受け取った日(省くと今日)、`issuedOn` は請求書に書かれた日付(省くと受け取った日)。`dueDate` を省くと、まとめた請求の中でいちばん遅い支払期日。請求書の支払期日が違うときは渡す。
- `file` は受け取ったファイル(10MB まで。渡し方は発行と同じ)。**紙で受け取った請求書は紙が原本で、写真は探すための写しとして付ける**(紙は会社で保存してもらう)。
- 同じ組織の記録は 1 つずつ通る。**`INVOICE_NUMBERING_CONFLICT` が返ったら、ほかの記録と重なっていて、何も書かれていない。** `invoices(direction: PURCHASE, partnerId:, number:)` で同じ請求書が記録されていないかを確かめてから、記録し直す。
- 記録すると、まとめた請求に `invoice` が付き、明細と金額が固まる(受注の発行と同じ)。
- 差は `difference`(書かれた金額 − 組み立てた金額。正なら請求書のほうが多い)。`isZero` が true なら差はない。`taxTotals` は税率の区分ごとの差。前の版の差も `history { difference { total } }` で読める。

### 直す・取り消す

受注の請求書と同じ `reissueInvoice`・`cancelInvoice` を使う(版が上がり、前の版は `history` に残る)。受け取った請求書では、`number`(相手の番号)・`receivedOn`・`statedTaxTotals`(渡すと丸ごと置き換わる)も直せる(受注の請求書に渡すと `INVALID_INVOICE`)。

```graphql
mutation { reissueInvoice(input: { invoiceId: "...", number: "TT-2381", statedTaxTotals: [{ taxCategory: STANDARD10, net: 30000, tax: 3000 }] }) {
  invoice { id version number statedTotal difference { total } } } }
```

- 相手の番号を変えるときも、同じ取引先の重複を見る(`DUPLICATE_INVOICE_NUMBER`)。
- 協力会社が請求書を出し直してきたら、出し直しで新しいファイルと金額を付ける。まとめる請求の組み合わせを変えるときは、取り消してから記録し直す(取り消した記録の番号は、もう一度使える)。
- 直す・取り消す前に、対象の記録と変える内容をユーザーに確かめる。

## 請求書を探す

```graphql
invoices(issuedFrom: "2026-04-01", issuedTo: "2027-03-31", partnerId: "...", direction: SALES, minTotal: 100000, maxTotal: 500000, states: [ISSUED], number: "2026-0042", from: $from, limit: 50) {
  results { id direction number version state issuedOn receivedOn closingDate dueDate net tax total statedTotal difference { total } partner { id name }
    billings { billingId contractName yearMonth periodFrom periodTo lines { name quantity unit unitAmount amount taxCategory note } executionScheduleIds }
    taxTotals { taxCategory ratePercent net tax } file { fileName contentType size contentUrl }
    history { version state issuedOn total recordedAt file { fileName contentUrl } } }
  continuationToken }
invoice(id: "...") { ... }
```

- 発行日(`issuedFrom` / `issuedTo`、両端を含む)・取引先・税込の合計(`minTotal` / `maxTotal`、両端を含む)・状態・番号(完全一致)・向きで絞る。受け取った請求書(`direction: PURCHASE`)では、発行日は請求書に書かれた日付、金額は書かれた金額(`statedTotal`)、番号は相手の番号で比べる。どれも省ける。`states` を省くと発行済みと取り消しの両方。発行日の新しい順。全部取るときは `bm_next_all.py`。
- `file { contentUrl }` は 10 分で切れる署名付き URL。社外に渡すものではない。前の版のファイルも `history { file { contentUrl } }` で取れる。

## 請求書の控えをまとめて取り出す

電子帳簿保存法の保存や、手元に控えを残すために、期間の請求書の記録とファイルを ZIP でまとめて取り出す。GraphQL ではなく REST。

```sh
GW=${CLAUDE_SKILL_DIR}/scripts/gw_request.py
python3 $GW GET bm-next /api/works/invoices/archive -q from=2026-04-01 -q to=2027-03-31 -o 請求書_2026年度.zip
```

- `from` / `to` は発行日(`yyyy-MM-dd`、両端を含む)。**1 回で 366 日まで。** 何年分も残すときは 1 年ずつ取る。`direction=sales` / `purchase` で向きを絞れる(省くと両方)。
- ZIP の中身: `invoices.csv`(UTF-8・BOM つき。版ごとに 1 行で、番号・版・状態・向き・取引先・発行日・締め日・支払期日・税抜・消費税・合計・記録日時・ZIP の中のファイルの場所。受け取った請求書の行は、番号が相手の番号、状態が「記録」で、受け取った日・書かれた税抜・消費税・合計・差の列も埋まる)、`invoices.json`(明細・税率ごとの合計・履歴を含む記録の全体)、`files/`(各版のファイル。`{番号}_v{版}_{ファイル名}`)。
- 取り消した請求書と、出し直す前の版も入る。訂正と削除の扱いは会社の事務処理規程で決める(版が残る作りはその運用に合う)。

## 契約のない作業

`worksWithoutContract(direction: SALES)` は、取引先がある(受注なら依頼元、発注なら実施する取引先)下書き・公開中の作業のうち、同じ向きの下書き・公開中の契約のどの項目にもリンクされていないものを返す。台帳を作るときの漏れの確認に使う。`works.work.read` も要る。

## 請求で追跡する項目

入金の確認や会計への連携のように、月の請求ごとに付けて追う値は、契約の `billingTagKeyIds` で宣言し、`setBillingTagValues` で付ける。請求書に入った月も付けられる。手順と例は [tags.md](tags.md)。
