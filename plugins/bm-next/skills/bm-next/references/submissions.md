# 予定と報告の提出

作業を共有している顧客の組織に、月ごとの作業予定と、実施の報告を提出する。画面では作業の「提出」タブの「予定」と「報告」にあたる。予定は実施の前、報告は実施のあとに提出する。

提出できるのは、自分の組織が登録し、顧客(`clientPartner`)と共有している作業。どちらも `partnerId` に顧客の取引先の ID を渡す。

## 提出する内容の設定

作業ごとに、手動で提出するか、自動で提出するかを設定できる。画面では作業台帳の「組織間連携」の「提出する内容」にあたる。

`work(id) { clientPartner { id name } clientSubmission { plan file { mode automaticFrom } } }`(`clientSubmission` は、顧客のいない作業では null)

`setWorkClientSubmission(input: { workId, plan, file })` → `{ work { id clientSubmission { plan file { mode } } } }`。省いた項目は変わらない

- `plan`: `MANUAL` 手動(最初の値)、`AUTOMATIC_CHANGES` 変更は自動。月の最初の提出は人が行い、そのあとの予定の変更が自動で届く。取り下げた月は、もう一度提出するまで届かない
- `file`: `MANUAL` 手動(最初の値)、`AUTOMATIC` 自動、`OMITTED` 提出しない(`workReportSubmissions` に並ばない)
- 自動の対象は、設定したあとに実施へ関連づけたファイル。それより前の分は未提出のまま残るので、`submitWorkReports` で提出する
- **`AUTOMATIC` にすると、あとで追加したファイルが確認なしに顧客に届く。設定する前に、対象の作業の一覧をユーザーに見せて確認する。** 「この顧客の定期清掃は、ファイルを自動で提出して」のような頼みでは、`works { id name clientPartner { id } clientSubmission { plan file { mode } } }` で対象を絞り、1 作業ずつ呼ぶ
- 顧客を変更すると、最初の値に戻る
- 必要なスコープは `works.submission.write`

## 予定

`workSubmissions(partnerId, yearMonth: { year, month }) { entries { workId workName role senderState hasSubmission currentSchedules { year month day timeFrames { from to } } submittedSchedules { year month day } } }`

- 自分が提出する分は `role: SENDER`。その月に実施がない作業は返らない
- `senderState`: `UNSUBMITTED` 未提出、`CHANGES_PENDING` 提出したあとに予定が変わった、`CURRENT` 提出済み、`WITHDRAWN` 取り下げた、`SKIPPED` 提出したあとに実施がなくなった(顧客の側に前の予定が残っているので、取り下げるかをユーザーに確かめる)
- `currentSchedules` が今の予定、`submittedSchedules` が前回の提出の内容

`submitWorkMonth(input: { partnerId, yearMonth, workIds })` → `{ results { workId status reason } }`

- `workIds` を省くと、その月の全部の作業を提出する。同じ内容をもう一度提出しても変わらない
- 取り下げは `withdrawWorkSubmission(input: { partnerId, yearMonth, workId })`

## 報告

今の報告の中身は、実施に関連づけたファイル([work-files.md](work-files.md))。

`workReportSubmissions(partnerId, yearMonth) { entries { workId workName state dueCount reportedCount executions { executionScheduleId state schedule { year month day } files { fileId fileName isSubmitted } } } }`

- `state`: `CHANGES_PENDING` 提出したあとにファイルが増えた、`UNSUBMITTED` 未提出、`NOT_REPORTED` 実施日を過ぎたがファイルがない、`SUBMITTED` 提出済み、`UPCOMING` 実施前。作業の `state` は、実施の状態のうちこの並びで先にあるもの
- `dueCount` は当日までの実施の数、`reportedCount` はそのうちファイルのある数
- ファイルごとに「顧客と共有」のオンとオフがあり(`relations { reportsToClient }`)、並ぶのはオンのものだけ。最初はオン。社内用のファイルは `setWorkFileReportsToClient(input: { fileId, target, reportsToClient: false })` でオフにする
- 協力会社から届いたファイルも並ぶ。顧客に提出するかは自分の組織が決める

`submitWorkReports(input: { partnerId, items: [{ workId, executionScheduleId, fileIds }] })` → `{ results { workId executionScheduleId fileId status reason } }`

- **提出する前に、作業・実施日・ファイル名の一覧をユーザーに見せて確認する。** 提出したファイルは相手の組織に残り、あとでやめても「取り下げ」と表示されるだけになる
- 提出したファイルは「顧客と共有」(`SHARED_WITH_CLIENT`)になり、顧客だけに届く。協力会社には届かない。届くまで数秒〜数十秒かかる
- `reason`: `DefinitionNotShared` 作業を顧客と共有していない、`WorkNotSubmittable` この顧客に提出する作業ではない、`ReportOmitted` 作業の設定が「提出しない」、`FileNotRelated` ファイルがその実施に関連づいていない、`FileNotSubmittable` 提出できないファイル(顧客と共有がオフのもの、顧客から届いたもの、協力会社が取り下げたもの)
- 必要なスコープは、読むのが `works.submission.read` と `works.file.read`、提出するのが `works.submission.write` と `works.file.write`
