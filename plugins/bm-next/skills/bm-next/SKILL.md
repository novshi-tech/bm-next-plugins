---
name: bm-next
description: ビルメンNEXT(ビルメンテナンス向けの業務プラットフォーム)の GraphQL API を API ゲートウェイ経由で操作する。業務(work)・1 回だけのスポットの作業と実施日・作業の休止期間(年末年始など)・割当(assignment)・不在・パートナー・実施月・月次の業務状況、施設・メーターと検針、組織・メンバー・ロール・API キー、System の組織からの顧客の組織の作成とその組織としての操作、LINE 公式アカウントのメッセージの受信の確認・受信した写真やファイルの取得・写真やファイルを添付した送信・連携済みメンバーへの一斉送信と LINE の友だちのメンバーへの連携、ファイルを置いて期限付きのリンクで社外に渡す共有ファイル、見積書・作業報告の写真などを取引先・作業・作業実施・契約に関連づけて置く作業のファイル、作業の中で社内や取引先の組織とやりとりする会話(メッセージの確認・返信・「確認しました」・対応済みにする)、取引先との契約(請求項目・単価・支払条件)の台帳と月ごとの請求(対象期間・支払期日・明細・税額、1 枚にまとめる候補)・その月の金額の調整・請求書の発行(番号・ファイル)と出し直し・取り消し・協力会社から受け取った請求書の記録と契約との突き合わせ・契約を取引先の組織と共有して契約と請求書を相手に届ける・取引先から届いた契約の受け入れ・請求書の検索とまとめての取り出し、実施や月ごとの請求に付けて追う項目(報告書の提出・入金の確認・会計への連携など)の値と変えた記録、予定と請求の一覧を名前で引くビュー(数・表示する項目・分け方)などの検索、一覧の取得・集計、登録・更新と、検針表の Excel 帳票テンプレートの作成・登録・出力を扱う。「ビルメンNEXT の業務を一覧して」「今月の割当を集計して」「施設のメーター一覧を出して」「不在を登録して」「○○さんのスポット、受注したので作って」「スポットの日程を来週の火曜に決めて」「日程未定のスポットを見せて」「検針表のテンプレートを登録して」「LINE に来たメッセージを見せて」「LINE で送られてきた写真をメールで転送して」「この写真を LINE で送って」「この報告書を顧客にリンクで共有して」「この見積書を○○さんの取引先に置いて」「今日の作業の写真を上げて」「○○ビルの見積書を探して」「この清掃員に LINE で送って」「清掃員みんなに LINE で一斉送信して」「LINE の友だちをメンバーに結んで」「○○ビルの見積書を契約に置いて」「○○ビルの清掃の契約を登録して」「12 月の請求を見せて」「今月の請求書を作って」「12 月は年末の分を引いて」「請求書を出し直して」「協力会社から届いた請求書を記録して」「この請求書、契約の金額と合ってるか見て」「去年発行した請求書を探して」「今年度の請求書の控えをまとめて落として」「契約のない作業を探して」「入金を確認した請求に印を付けて」「会計に連携した請求を記録して」「入金がまだの請求を出して」「この契約を○○さんの組織と共有して」「届いた契約を見せて」「契約の共有をやめて」「報告書が出ていない実施を探して」「報告書待ちのビューを見せて」「未請求のビューを作って」「顧客の組織を作って」「この組織として作業を入れて」「未対応のメッセージを見せて」「このメッセージは対応済みにして」「届いた報告書で未対応のものを見せて」「この作業の先月のやりとりを見せて」「協力会社にこの作業のことで連絡して」などの依頼で使う。
---

# ビルメンNEXT API

ビルメンNEXT の GraphQL API を、API ゲートウェイ経由で呼び出す。トークンの発行とスクリプトの基本的な使い方は、`heddleway` プラグインの `heddleway` スキルに従う。

## 手順

1. `heddleway` スキルの手順で、作業する組織のコネクタ(「コネクタの選び方」)を選び、サービス `bm-next` の認証情報を選んでトークンを発行し、`GW_TOKEN` と `GW_BASE_URL` を設定する。
   - 認証情報はビルメンNEXT の API キー(`bmn_` で始まる)。ユーザーがビルメンNEXT で発行し、ゲートウェイの画面で登録する。Claude が `createApiKey` で発行してはいけない(キーが会話に残る)。
   - 1 つのゲートウェイにつなげるキーは 1 つ。ビルメンNEXT の別の組織のキーは、その組織のゲートウェイのコネクタにある。
2. まず `{ myOrganization { id name } myScopes }` で、どの組織として動いているかと、使えるスコープを確かめる。
3. 使うクエリやミューテーションを [references/schema.md](references/schema.md) で探す。見出しは `## query works`、`## mutation createRole`、`## type Work` の形なので、`grep -n "^## query works" references/schema.md` のように検索して、その節だけ読む。ファイル全体は大きいので、丸ごと読まない。
4. スクリプトで呼び出す。
   - 1 回のクエリやミューテーション: `scripts/bm_next_graphql.py`
   - 一覧の全ページ取得: `scripts/bm_next_all.py`(`continuationToken` をたどる)

```sh
BM=${CLAUDE_SKILL_DIR}/scripts
python3 $BM/bm_next_graphql.py '{ myOrganization { id name } myScopes }'
python3 $BM/bm_next_graphql.py 'query($y: Int!, $m: Int!) { executionMonth(year: $y, month: $m) { id status } }' --vars '{"y": 2026, "m": 9}'
python3 $BM/bm_next_all.py 'query($from: String) { works(from: $from) { results { id name status } continuationToken } }' --csv id,name,status -o works.csv
```

長いクエリは `@query.graphql` のようにファイルから読ませる(`--vars @vars.json` も同じ)。

## API の要点

- 入り口は `POST /graphql` 1 つだけ。ゲートウェイ経由では `<base_url>/bm-next/graphql`。スクリプトが組み立てるので、パスは意識しなくてよい。
- **エラーは HTTP 200 で返る。** 認証に失敗しても 200 で、本文の `errors` に入る。API キーが無効・失効・未登録のときは `extensions.code` が `AUTH_NOT_AUTHENTICATED` になる。スクリプトは `errors` があると標準エラーに出して、終了コード 1 で終わる。
- 使えるクエリとミューテーションは、キーの持ち主のロールに付いたスコープで決まる。スコープがないと、そのフィールドはエラーになる。リファレンスの「必要な権限」の `scope` を、`myScopes` と突き合わせる。
- 一覧は `{ results, continuationToken }` を返す。次のページは、`continuationToken` を `from` 引数に渡す。件数の引数は、`limit`、`count`、`first` とクエリごとに名前が違う。
- ID はすべて文字列(`String`)。日付は `LocalDate`(`2026-09-01`)、日時は `DateTime`(ISO 8601)。
- 状態は enum(`GenericEntityStatus` は `DRAFT`、`PUBLISHED`、`ARCHIVED`)。一覧の `statuses` などの引数で絞る。既定でアーカイブ済みが含まれるかは、クエリごとに違うので確かめる。
- ミューテーションは、`input` を 1 つ取り、結果を包んだ `...Payload` を返す。返してほしい項目は、自分で選ぶ。

## 主なリソース

| やりたいこと | クエリ |
|---|---|
| 自分の組織・スコープ・契約 | `myOrganization`、`myScopes`、`myEntitlements` |
| 業務(作業の定義) | `works`、`work`、`workTagKeys` |
| 実施・請求で追跡する項目の値 | `setExecutionTagValues`、`setBillingTagValues`、実施・請求の `tags`・`tagAssignment` |
| ビュー(名前つきの予定・請求の一覧と数) | `savedWorkFilters`、`savedWorkFilterCounts`、`savedWorkFilterExecutionSchedules`、`savedWorkFilterBillings`、`createSavedWorkFilter`、`updateSavedWorkFilter` |
| スポット(1 回だけの作業) | `spotWorks`、`createWork`(`frequency: ONCE`)、`scheduleSpotWork`、`updateWork`(`spotWindow`) |
| 業務の割当 | `assignments`、`assignment`、`worker`、`createAssignment`、`updateAssignment`(適用開始日つき)、`deleteAssignment` |
| 月次の実施状況 | `executionMonths`、`monthlyWorkStatuses`、`monthlyWorkStatus` |
| 不在・祝日 | `absences`、`absencesByMonth`、`nationalHolidays` |
| パートナー(取引先の組織) | `partners`、`organizationLinks` |
| 施設・メーター・検針 | `facilities`、`facility`、`meters`、`meterChanges` |
| メンバー・ロール・API キー | `members`、`roles`、`myApiKeys`。ほかのメンバーの API キーは `member(id) { apiKeys { results { id name createdAt isRevoked } } }`(メンバーの編集の権限が要る)。`revokeApiKey` で失効、`revokeMemberSessions` でそのメンバーをすべての端末からログアウト(5 分以内)。どちらも相手の利用が止まるので、対象の名前を見せて確認を取ってから実行する |
| 顧客の組織を作る・探す(System 組織のキーだけ) | `createCustomerOrganization`、`organizations` |
| LINE 公式アカウント | `personConversations`、`personConversation`、`resolvePersonConversation`、`lineEvents`、`lineConversation`、`lineTalks`、`lineTalk`、`sendLineMessage`、`lineBroadcastRecipients`、`sendLineBroadcast`、`lineLinkCandidates`、`linkLineAccountFromMessage` |
| 共有ファイル・共有リンク | `uploadSharedFile`、`createFileShareLink`、`revokeFileShareLink`、`deleteSharedFile`、`sharedFiles`、`sharedFile` |
| 作業のファイル | `uploadWorkFile`、`workFiles`、`workFile`、`updateWorkFile`、`relateWorkFile`、`unrelateWorkFile`、`setWorkFileSharing`、`resolveWorkFiles`、`deleteWorkFile`、`createWorkFileShareLink`、`revokeWorkFileShareLink` |
| 予定と報告の提出 | `workSubmissions`、`submitWorkMonth`、`withdrawWorkSubmission`、`workReportSubmissions`、`submitWorkReports`、`setWorkClientSubmission`、`setWorkFileReportsToClient` |
| 作業の会話(メッセージ) | `workConversations`、`workConversationTabs`、`workMessages`、`workMessageRecipients`、`sendWorkMessage`、`acknowledgeWorkMessage`、`editWorkMessage`、`retractWorkMessage`、`markWorkConversationRead` |
| 契約と月の請求 | `contracts`、`contract`、`createContract`、`updateContract`、`updateContractStatus`、`reviseContract`、`shareContract`、`endContractShare`、`spotContracts`、`scheduleSpotContract`、`createBillingMonth`、`billingMonth`、`billings`、`billing`、`worksWithoutContract` |
| 請求の調整と請求書 | `setBillingAdjustment`、`deleteBillingAdjustment`、`billingAdjustment`、`nextInvoiceNumber`、`issueInvoice`、`recordReceivedInvoice`、`reissueInvoice`、`cancelInvoice`、`invoices`、`invoice`、REST の `/api/works/invoices/archive` |
| Excel 帳票のテンプレート | `facilityReportTemplate`、`uploadFacilityReportTemplate`、`deleteFacilityReportTemplate` |

## LINE 公式アカウントの送受信

組織の LINE 公式アカウントに届いたメッセージと、ビルメンNEXT から送ったメッセージの原本を読み(`lineEvents`、`lineConversation`)、受信した写真・ファイルの中身を取り(`contentUrl`)、テキストや写真・ファイルを送り(`sendLineMessage`)、LINE の友だちをメンバーに結ぶ(`lineLinkCandidates`、`linkLineAccountFromMessage`)。使う前に [references/line.md](references/line.md) を読む。

- 読む・送るには `platform.line-message.read` / `.send` のスコープが要る。組み込みのオーナーのロールには入っていない。
- `lineEvents` は `endCursor` と `hasMore` で続きを読む形なので、`bm_next_all.py` は使えない。
- 返信していない人は `personConversations(unresolvedOnly: true)`(画面の「受信」に並ぶ LINE と同じ)。「未対応」の印は組織で共通で、`sendLineMessage` で返信すると消える。返信せずに済んだものは、ユーザーに確かめてから `resolvePersonConversation` で対応済みにする。
- 送る宛先は LINE の userId(`U...`)。送る前に宛先・本文・添付(ファイル名)をユーザーに確認し、`retryKey` に UUID を渡す。失敗も `result` の enum で返る。
- LINE の管理画面から返した分は原本に残らない。
- 受信した画像・ファイルは `contentUrl`(10 分で切れる署名付き URL)から認証なしで落とす。メールで転送するときは URL を貼らずに添付する。
- 写真やファイルを送るときは、先に共有ファイルとして置いて `attachments` に ID を渡す(本文と合わせて 5 通まで)。
- 何人かに同じメッセージを送るときは `sendLineBroadcast`(宛先は LINE を連携したメンバーだけ、`lineBroadcastRecipients` で見る。200 人まで)。月の送信数は人数分使うので、人数と名前を見せて確認してから送る。送れなかった人だけを同じ `retryKey` で送り直せる。

## スポット(1 回だけの作業)

定期でない 1 回だけの仕事は、頻度 `ONCE` の作業(スポット)にする。担当枠・割当・ファイル・取引先との共有は定期と同じように使える。

- **`works` は頻度を指定しないと定期だけを返す。** スポットは `spotWorks(state: UNSCHEDULED | SCHEDULED | DONE)` で引く。日程未定・予定あり(今日以降の実施日がある)は全部、実施済みは新しい順に `limit` 件(既定 50)。頻度でまとめて見たいときは `works(frequencies: [ONCE])`。
- 日程は `spot { occurrences { id date } dates earliestDate dueDate state }`。`occurrences` が実施日(何日もかける仕事は複数)で、それぞれ変わらない `id` を持つ。`dates` は実施日の日付だけの一覧(読むだけ)。`earliestDate` が「いつごろから」、`dueDate` が「いつまでに」。実施日のある月にだけ実施予定ができ、日程未定のスポットはどの月にも出ない。
- スポットの実施予定の `id` は `作業の ID-実施日の id` で、日付を動かしても(月をまたいでも)変わらない。実施に関連づけたファイルや打刻は、日付を動かしてもその実施についたまま。
- 作る: `createWork(input: { name, frequency: ONCE, spot: { dueDate: "2027-01-31" } })` で作り、取引先は `setWorkClientPartner` で付ける。開始日などの `scheduleConstraint` の期間は使わない(時間帯 `timeFrames` は使う)。スポットを作るのは受注してから。
- 実施日を決める・変える: `scheduleSpotWork(input: { workId, occurrences: [{ id: "3f2a9c1b7d40", date: "2027-01-25" }, { date: "2027-01-26" }] })`。**渡した一覧で丸ごと置き換わる**(`[]` で日程未定に戻る)。
  - 日付を動かすときは、先に `work(id:) { spot { occurrences { id date } } }` を読み、動かす実施日の `id` を付けて新しい日付を渡す。同じ実施のまま日付だけ変わる。動かさない実施日も `id` と今の日付のまま全部渡す
  - `id` のない日付は新しい実施日として足す。動かすつもりの日付を `id` なしで渡すと、別の実施になり、前の実施に関連づけたファイルや打刻がついてこない
  - 一覧にない実施日はなくなる。知らない `id` を渡すとエラー
  - 月をまたいで動かしてよく、古い月の実施予定は消えて新しい月にできる。日付が動いた・なくなった実施日の、実施予定の画面での日付の調整は消える。実施済みの日付を外すときはユーザーに確かめる
- 「いつごろから」「いつまでに」を変える: `updateWork(input: { id, spotWindow: { earliestDate, dueDate } })`。2 つとも置き換わる(`null` で消える)。
- 見積書: 見積の段階では契約を下書きで作り、見積書をその契約に関連づける([references/contracts.md](references/contracts.md) の「見積書・契約書」)。受注したら契約を公開し、スポットを作って請求項目にリンクし、同じ見積書をスポットにも関連づけてよい。前に取引先に関連づけた見積書はそのまま読めるので、契約がないときは取引先の見積書(`workFiles`)を探し、どれかをユーザーに確かめてから契約とスポットに関連づける(`relateWorkFile`)。
- 不定期にくり返す仕事は毎回別のスポットにする。前回のスポットを読み、名前・担当枠・時間帯・取引先・タグを写して `createWork` で作り、日程は空にする。
- スポットと定期の切り替え(`updateWork` の `frequency`)は下書きのうちだけできる。

## 定期の作業のスケジュールを変える(適用開始日)

曜日・日にち・時間帯・頻度などのくり返しの条件は、**いつから変えるか(適用開始日)** と一緒に変える。適用開始日より前の実施は変更前の条件のまま残り、タグ・ファイル・作業報告・日付の調整も関連づいたまま残る。

- 変える: `updateWork(input: { id, scheduleConstraint: { daysOfWeek: [{ dayOfWeek: TUESDAY }] }, scheduleEffectiveFrom: "2026-12-01" })`。
- **変える前に、今の条件・`scheduleEffectiveFrom`・`pastSchedules` を読む。** 省いた条件には、最新の条件(`scheduleConstraint`)の値が入る。適用開始日が今の `scheduleEffectiveFrom` より前のときは、その日付の条件と最新の条件が違うので、`daysOfWeek`・`daysOfMonth`・`months`・`timeFrames`・`excludesNationalHolidays` などを省かずに全部渡す。
- **頻度を変えるときは、前の頻度の条件が残らないように全部渡す。** 使わない条件は空にする: `months: []`、`daysOfMonth: []`、`daysOfWeek: []`、`timeFrames: []`、`byYears: { interval: 0, startYear: 0 }`(`null` は「今のまま」)。月次は `months` が空なら毎月。日次は曜日も日にちも空だと毎日の実施になる。
- 適用開始日の決め方: 「来月から火曜に変えて」なら来月 1 日。「登録を間違えていたので直して」なら作業の開始日(`scheduleConstraint { startDate }`)で、過去の実施も作り直される(毎月・毎年の作業でも、開始日が 1 日でなくてよい)。`pastSchedules` は全部消えるので、空でないときは中身をユーザーに見せて確かめ、残す変更は、そのあと日付の古い順に登録し直す。どちらか分からないときはユーザーに確かめる。
- 毎月・毎年の作業と頻度の変更は月の単位なので、月の 1 日を渡す(ほかの日は `WORK_SCHEDULE_EFFECTIVE_FROM_INVALID`)。日次の作業の中での変更は、月の途中からもできる。
- 省くと、公開中の作業は翌日(月の単位なら翌月 1 日)から変わる。先の日付からの変更が登録済みなら、その条件を直す。登録済みの変更を遅らせるときは、同じ条件で新しい日付を渡す。下書きの作業は最初から変わる。
- 適用開始日より先に登録していた変更は、新しい変更に置き換わる。
- 読む: `work { frequency scheduleConstraint { ... } scheduleEffectiveFrom pastSchedules { until frequency scheduleConstraint { ... } } }`。`scheduleConstraint` は最新の条件で、適用開始日が先の日付なら、まだ始まっていない条件が返る。ある日付の条件は、`until` がその日付より後の最初の `pastSchedules`、なければ最新の条件。`until` の日は含まない。`pastSchedules` の中の開始日・終了日・休止期間は使わず、作業の値を見る。
- 開始日・終了日・休止期間は作業全体に 1 つで、適用開始日は効かない。
- 記録のある実施が消える変更は `WORK_SCHEDULE_DETACHES_RECORDS` の誤りになり、保存されない。`extensions.executions` に消える実施(`date`、日の決まらない実施は `year`・`month`)と、記録の数(`tags`・`files`・`activities`(作業報告)・`adjustments`(日付の調整))が入る。**一覧をユーザーに見せ、了承をもらってから** `detachesRecords: true` を付けて送り直す。適用開始日の間違いのこともあるので、まず日付を確かめる。
- `WORK_SCHEDULE_CONFLICT` は、同時にほかの人がスケジュールを変えたとき。読み直してからやり直す。

## 作業名・タグ・取引先・担当枠を変える(反映される月)

作業名・表示名・タグ・追跡する項目・取引先・協力会社・担当枠の変更は、**今月から先の実施予定に反映される**。先月までの実施予定には、当時の内容が残る。

- 「先月の分も直して」「書き間違いだったので過去も直して」のときは、作業を直したあとに `reflectWorkToPastMonths(input: { workId, from: { year: 2026, month: 11 } })` を呼ぶ。`from` の月から先の実施予定に、作業台帳の今の内容がまとめて反映される(項目は選べない)。割当・日程の調整・実施のタグの値は変わらない。
- 担当枠の必要人数・必要工数も一緒に反映され、過去の充足の判定が変わることがある。呼ぶ前に、その月の内容(`executionMonth(year, month) { monthlyWorkStatus(workId) { work { name tags { ... } assignmentFrames { ... } } } }`)と今の作業を比べ、変わる項目をユーザーに見せて確かめる。
- 作業の更新がエラーで止まり、実施予定の一部が古いまま残ったときも、`reflectWorkToPastMonths` でそろえ直せる(今月から先も作り直される)。
- 受信した作業の「カレンダーで非表示」(`isHidden`)は、過去の月にもすぐに反映される。
- 実施の `workTags` はその月の作業のタグ、`work { tags }` は作業台帳の今のタグ。
- 作業をアーカイブすると、今月から先の実施予定が消え、先月までは残る。月の途中で契約が終わった作業は、`scheduleConstraint { endDate }` に終了日を入れ、その月が過ぎてからアーカイブする。

## 割当を変える・終える(適用開始日)

担当者・稼働日(曜日)・稼働時間帯も、**いつから変えるか(適用開始日)** と一緒に変える。適用開始日より前の実施には、変更前の担当者と担当時間が残る。

- 変える: `updateAssignment(input: { id, organizationId, workId, assignmentFrameId, worker: { id, type: INTERNAL }, effectiveFrom: "2027-01-01" }) { assignment { id } endedAssignment { id } }`。変える前に `assignment(id)` で今の担当者・条件・期間を読む。省いた項目は今のまま。
- **割当の ID が変わることがある。** 今の割当は適用開始日の前日で終わり(`endedAssignment`)、新しい割当(`assignment`)が適用開始日から始まる。続けて操作するときは `assignment` の ID を使う。`endedAssignment` が `null` なら、同じ割当を書き換えている。
- 引き継ぎには `effectiveFrom` を使う。`scheduleConstraint { startDate }` は割当そのものの開始日で、後ろの日付にすると、それまでの担当者がいなくなる。
- 適用開始日の決め方: 「来月から B さんに代えて」なら来月 1 日。「間違えて登録していたので直して」なら割当の開始日(`scheduleConstraint { startDate }`)で、割当の期間全体が変わる。どちらか分からないときはユーザーに確かめる。
- 毎月・毎年の作業では月の 1 日を渡す。ほかの日や、割当の終了日より後は `ASSIGNMENT_EFFECTIVE_FROM_INVALID`。省くと翌日(毎月・毎年の作業は翌月 1 日)から変わり、作業のスケジュールの変更が先の日付で登録済みなら、その日付から変わる。
- 作業の曜日を変えたら、その作業の割当(`assignments(workId)`)の `daysOfWeek` も見る。前の曜日だけを指定した割当は新しい実施日に当たらず欠員になるので、同じ適用開始日で割当も変える。
- 「担当を外して」「辞めたので外して」は、いつまで担当したかを確かめて終了日を入れる: `updateAssignment(input: { ..., scheduleConstraint: { endDate: "2026-12-31" } })`。それまでの実施の担当者は残る。
- `deleteAssignment(input: { id })` は、登録を間違えた割当を取り消すときに使う。過去の実施からも担当者が消える。
- 昨日までの実施の担当者か担当時間が変わる変更と削除は `ASSIGNMENT_CHANGES_PAST` の誤りになり、保存されない。`extensions.executions` に、変わる実施(`date`、日の決まらない実施は `year`・`month`)と、変更前・変更後の担当者(`before`・`after`)が入る。**一覧をユーザーに見せ、了承をもらってから** `changesPast: true` を付けて送り直す。適用開始日や終了日の間違いのこともあるので、まず日付を確かめる。
- `ASSIGNMENT_CONFLICT` は、同時にほかの人が割当を変えたとき。読み直してからやり直す。保存できたか分からない失敗(タイムアウトなど)のときも、先に `assignments(workId)` を読み直す。割当がもう分かれていれば、変更は保存されている。

## 作業の休止期間(年末年始など)

作業ごとに、臨時に休む期間(年末年始・建物の休館など)を持てる。期間内の日付には実施予定が作られない。日付の決まらない月次・年次の予定には効かない。

- 読む: `works` / `work` の `scheduleConstraint { excludedPeriods { name startDate endDate } }`。開始日・終了日を含む。
- 変える: `updateWork(input: { ..., scheduleConstraint: { excludedPeriods: [{ name: "年末年始", startDate: "2026-12-29", endDate: "2027-01-03" }] } })`。`excludedPeriods` は**渡した内容で丸ごと置き換わる**(省くと今のまま、`[]` で全部消える)。足すときは、今の期間を読んでから新しい期間を加えたリストを渡す。`name` は 50 文字まで、終了日は開始日以降。
- 何件もの作業にまとめて同じ期間を入れるときは、対象の作業(受信した作業・アーカイブ済みは除く)と期間をユーザーに見せて確認してから、1 件ずつ `updateWork` する。期間内に記録のある実施があると `WORK_SCHEDULE_DETACHES_RECORDS` になるので、上の節のとおり一覧を見せて確かめる。

## 共有ファイル(期限付きのリンクで社外に渡す)

組織のファイルを置き(`uploadSharedFile`、10MB まで)、渡す相手ごとに期限付きのリンク(`createFileShareLink`、30 日まで)を発行する。リンクはログインなしで開け、相手ごとに取り消せて、開かれたかも分かる。協力会社の報告書を顧客に共有する、メールの添付が重いときにリンクで渡す、などに使う。使う前に [references/shared-files.md](references/shared-files.md) を読む。リンクを社外に出す前に、ファイルと相手をユーザーに確認する。

## 作業のファイル(取引先・作業・作業実施に関連づける)

見積書・契約書・図面・作業報告の写真などを置き(`uploadWorkFile`、10MB まで)、取引先・作業・作業実施・契約に関連づける。画面の取引先・作業台帳・実施予定・契約の詳細に出て、ファイル名と説明で探せる(`workFiles`)。上げるときは中身を読んで、後から探せる一行の説明を付ける。作業・作業実施・契約への関連づけを「取引先と共有」にすると(`setWorkFileSharing`)、その作業・契約でつながった取引先の組織(元請け・協力会社)にも届く。つながっていない相手にはリンク(`createWorkFileShareLink`)で渡す。使う前に [references/work-files.md](references/work-files.md) を読む。仕事の記録として残すものはここに置き、LINE の添付は共有ファイルを使う。フォルダにたまった過去のファイルをまとめて取り込むときは、`file-import` スキルを使う。

## 予定と報告の提出

顧客の組織に、月ごとの作業予定(`submitWorkMonth`)と、実施の報告書などのファイル(`submitWorkReports`)を提出する。「1 月の予定を顧客に提出して」「まだ提出していない報告書はある?」のような依頼で使う。作業ごとに手動・自動・提出しないも設定できる(「この顧客の定期清掃は、ファイルを自動で提出して」)。使う前に [references/submissions.md](references/submissions.md) を読む。提出した内容は相手の組織に残るので、提出の前に対象をユーザーに確認する。

## 作業の会話(メッセージ)

作業 × 実施月 × 相手ごとの会話を読み書きする。`partnerId` を省くと社内、渡すとその取引先の組織に届く。使う前に [references/messages.md](references/messages.md) を読む。

- 自分の未対応は `workConversations(unresolvedOnly: true)`、ほかの人の分も含めるなら `unresolvedByAnyone: true`(画面の「受信」に並ぶ会話と同じ)、会話の全文は `workMessages`。取引先から届いたファイルの未対応は `workFiles(unresolvedOnly: true)`([work-files.md](references/work-files.md) の「対応済みにする」)。「受信」全体を確かめるときは、LINE の `personConversations(unresolvedOnly: true)` も読む。
- **送る前に、相手の会社名(または「社内」)・宛先・本文の全文をユーザーに見せて確かめる。** 間違えて送ったものは `retractWorkMessage` で取り消せる(両社の画面から本文が消え、取り消したことだけが残る。元に戻せない)。送信済みの通知メールは残る。内容の訂正には、前の本文が残る `editWorkMessage` を使う。
- 内容を確かめたことだけを伝えるときは、`acknowledgeWorkMessage`(「確認しました」)を使う。

## 契約と月の請求・請求書

取引先との契約(請求項目・数量・単価(税抜)・税率区分・適用期間・リンクする作業・支払条件)を台帳に置き(`createContract`、下書きで作り `updateContractStatus` で公開)、発生月ごとの請求(対象期間・締め日・支払期日・明細・税額)を読み(`billings`)、その月の調整を置き、請求書を発行する。受注(`SALES`)と発注(`PURCHASE`)を同じ形で持つ。使う前に [references/contracts.md](references/contracts.md) を読む。

- `works.contract.read` / `.write` のスコープが要る。金額が入るので、現場スタッフのロールには付かない。
- 月の請求は、先に `createBillingMonth` でその月を作ってから読む。作っていない月の `billings` は空。
- 見積の段階では契約を下書きで作って見積書を関連づける(`workFiles` の先 `CONTRACT`)。受注したら作業(スポットを含む)を作って請求項目にリンクし、契約を公開する。
- `updateContract` の `items` は渡した一覧で丸ごと置き換わる。今の項目を読み、直す項目には `id` を付けて渡す。
- 単価などの取り決めが変わるときは `reviseContract` で改定する(今の契約が前の月の末日で終わり、改定した内容の契約が `fromMonth` から始まる。[references/contracts.md](references/contracts.md) の「改定する」)。
- 公開中の契約の変更で、締め日を過ぎた、請求書に入っていない月の請求が変わるときは、保存されずに `CONTRACT_CHANGES_PAST_BILLINGS` の誤りになる。`extensions.billings` の月と変更前後の金額をユーザーに見せ、改定(「来月から 9 万円になった」)か、訂正(「金額を間違えて登録していた」)かを確かめる。改定なら `reviseContract`、訂正なら `changesPastBillings: true` を付けて保存し直す。**確かめずに `changesPastBillings: true` を付けない。**
- その月だけ金額を変えるときは、契約を直さずに調整を置く(`setBillingAdjustment`、渡した中身で丸ごと置き換わる)。
- 請求書(受注)の流れ: 請求を読む(`billings`)→ 番号を見る(`nextInvoiceNumber`)→ その会社の書式で帳票を作る → ユーザーに確かめる → 発行でファイルと一緒に記録する(`issueInvoice`)。番号が使われていたら(`DUPLICATE_INVOICE_NUMBER`)番号を直して作り直す。ほかの発行と重なったら(`INVOICE_NUMBERING_CONFLICT`。何も書かれていない)番号を見直して発行し直す。
- 発行した請求は、契約や調整を直しても金額が変わらない。直すときは出し直す(`reissueInvoice`、版が上がる。金額を写し直すなら `recalculate: true`)。組み合わせを変えるときは取り消して(`cancelInvoice`)発行し直す。出し直し・取り消しの前にユーザーに確かめる。
- 請求書の記録は発行日・取引先・金額で探せ(`invoices`)、期間の記録とファイルを ZIP でまとめて取り出せる(REST の `/api/works/invoices/archive`、1 回 366 日まで)。
- 受け取った請求書(発注)の流れ: 届いた請求書のファイルを読む → 発注の請求(`billings(direction: PURCHASE)`)と突き合わせる → 金額の差をユーザーに見せて確かめる → 記録する(`recordReceivedInvoice`。相手の番号・受け取った日・書かれた金額・ファイル)。差は記録の `difference` で読める。同じ取引先の同じ番号はもう記録されている(`DUPLICATE_INVOICE_NUMBER`)。直す・取り消すは受注と同じ `reissueInvoice`・`cancelInvoice`。
- 支払の実行・消込、会計ソフトへの書き出しはまだない。入金を確かめた・会計に連携したことは、請求のタグで追う(次の節)。
- 取引先もビルメンNEXT を使っていて組織間接続でつながっていれば、契約を共有できる(`shareContract`、やめるのは `endContractShare`。公開した契約だけ)。相手には向きが逆の契約が**下書き**で届き、相手が公開するのが受け入れの合図。届くのは名前・請求の日程・支払条件・請求項目と月の調整で、請求書のある月には反映されない。タグ・請求で追跡する項目・別の請求書にするか・社内メモ(`internalNote`)・「社内だけ」のファイルは届かない。契約のファイルも「取引先と共有」にすると相手の契約に届く。**共有を始める前に、契約・相手・届く内容をユーザーに確かめる。**
- 共有した契約の請求を受注する側が発行すると、発注する側に受け取った請求書(`origin` 付き)として届く(同じ番号を先に手で記録していたら、その記録に付く)。届いた契約の届く項目と月の調整、届いた請求書の出し直し・取り消しは、共有が続いているあいだ受け取った側では直せない(送り元に頼む)。詳しくは [references/contracts.md](references/contracts.md) の「取引先の組織と共有する」。

## タグと、実施・請求で追跡する項目

タグのキーには付ける先(`target`: 作業 `WORK`・実施 `EXECUTION`・請求 `BILLING`・契約 `CONTRACT`)がある。作業に「実施のステータス項目」(`executionTagKeyIds`)、契約に「請求のステータス項目」(`billingTagKeyIds`)を宣言すると、実施ごと・月の請求ごとに値を付けて追える(報告書の提出、入金の確認、会計への連携など)。使う前に [references/tags.md](references/tags.md) を読む。

- 値を変える: `setExecutionTagValues`(scope `works.schedule.adjust`)・`setBillingTagValues`(`works.contract.write`)。渡した項目だけが変わる。請求書に入った月も変えられる(金額は変わらない)。
- 読む: 実施・請求の `tags`(宣言の順に全項目。値を付けていなければ最初の選択肢か空)。だれが・いつ・どこから(画面・API・打刻)変えたかは `tagAssignment { history }`。
- 打刻で入れる: 実施の選択式のキーに `valueOnVisitEnd`(選択肢の `value`)を設定すると、その項目を追跡する実施に終了の打刻が入ったとき、値が最初のままならその値が入る(出どころ `VISIT`)。打刻を使う組織では「実施した」を人が付けなくてよい。詳しくは [references/tags.md](references/tags.md) の「打刻の終了で値を入れる」。
- 一覧の値は数秒遅れて変わる。変えた直後はミューテーションの返り値を見る。
- まとめて付けるときは、対象の請求・実施と値をユーザーに見せて確かめてから 1 件ずつ付ける。
- ビュー: 保存フィルターに、実施・請求の値の条件(`derivedTagValues`)・一覧に出す項目と分け方(`display`)を足したもの。見るのは表示中の月だけ。「報告書待ちを見せて」と名前で言われたら、`savedWorkFilters` で ID を引いて `savedWorkFilterExecutionSchedules`(請求は `savedWorkFilterBillings`)で読む。数は `savedWorkFilterCounts`。作り方は [references/tags.md](references/tags.md) の「ビュー」。

## Excel 帳票のテンプレート

検針表は、施設ごとに登録した Excel テンプレートに差し込んで出力できる。テンプレートを作る・直す・登録する・出力を確かめるときは、[references/report-templates.md](references/report-templates.md) を読む。トークンの書き方(`{{report.month}}`、`{{meter.value}}` など)、方式(テーブル方式・旧方式・固定セル方式)、`openpyxl` での作り方、登録と出力の手順がある。

- 登録の前に `scripts/bm_next_template_check.py` で、サーバーに拒否されないかを確かめる。
- 出力は GraphQL ではなく REST(`/api/meter-reading/facilities/{id}/reports/{yyyyMM}/export`)。`scripts/gw_request.py`(`heddleway` スキルのものと同じ)でダウンロードする。

## System の組織から顧客の組織を作る・操作する

System 組織のメンバーのキーだけが使える。顧客の組織を作り、その組織として取引先・作業・契約などを入れる。

- 作る前に、組織名をユーザーに確認する。同じ名前の組織も作れるので、先に `organizations(search: "名前") { results { id name kind } }` で、もうないかを確かめる。
- `createCustomerOrganization(input: { name: "..." }) { result organization { id name } }` で、名前だけの空の組織を作る。名前は前後の空白を除いて 100 文字まで(空や 100 文字を超えると `INVALID_NAME`)。メンバーは作られず、今のキーのセッションもそのまま。
- 以後は `--act-as <組織ID>` を付けて、その組織として操作する(`bm_next_graphql.py`・`bm_next_all.py` のどちらでも使える)。はじめに `{ myOrganization { id name } }` で、目的の組織になっているかを確かめる。
- 組織 ID は `organizations(search:)` で探す。
- 実在の顧客に対応する組織を作るときは、その顧客にメンバーを渡すまで、中身は自分たちが入れたものだと分かるようにしておく(作業・契約の説明や社内メモに、入れた日と入れた側を書くなど)。
- 作ったばかりの組織にはメンバーがいない。`--act-as` を付けて `createMember` でメンバーを作れるが、組み込みのオーナーのロールは API で付けられない。顧客にメンバーを渡す手順は、ユーザーに確かめてから進める。

## 注意

- 登録・更新・削除・ミューテーション全般は、実行前に対象と内容をユーザーに確認する。
- `X-Act-As-Organization`(`--act-as 組織ID`)は、System 組織のメンバーのキーだけが使える。別の組織として動くので、指定するときは対象の組織をユーザーに確認し、結果にどの組織のデータかを書く。
- 必要な項目だけを選び、深いネストを避ける。全件が要るときは `bm_next_all.py` を使い、同じデータを何度も取らずにファイルに保存して使い回す。
- 件数や合計を報告するときは、取得した件数を確かめる。ページが途中で切れていないか(`continuationToken` が空で終わったか)を見る。
- リファレンスはスキーマから自動生成したもの。ビルメンNEXT のリポジトリの `plugins/bm-next/tools/gen-reference.py` で作り直す(API を変える PR で一緒に直す)。
