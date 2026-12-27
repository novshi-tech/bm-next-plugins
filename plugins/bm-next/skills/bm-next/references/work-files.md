# 作業のファイル

見積書・作業報告の写真・図面・契約書などを、ビルメンNEXT の**取引先・作業・作業実施・契約**に関連づけて置く。置いたファイルは画面の取引先・作業台帳・実施予定・契約の詳細に出て、名前と説明で探せる。社外には期限付きのリンクで渡せる。各フィールドの型は [schema.md](schema.md) の `## mutation uploadWorkFile`、`## type WorkFile`、`## input WorkFileTargetInput` などを見る。

LINE で送る添付は、これとは別の共有ファイル([shared-files.md](shared-files.md))を使う。仕事の記録として残すものは作業のファイルに置く。

## 必要なスコープ

| 操作 | スコープ |
|---|---|
| 読む(`workFiles`、`workFile`、`links`、`contentUrl`)・対応済みにする | `works.file.read` |
| 上げる・直す・関連づける・外す・消す・リンクの発行と取り消し | `works.file.write`(リンクは社外公開になる) |
| 契約(`CONTRACT`)に関連づける・外す・契約で引く | 上に加えて `works.contract.read`(ないと `AUTH_NOT_AUTHORIZED`) |

組み込みのオーナーのロールには全部入っている。

## 関連づける先

`WorkFileTargetInput { targetType, partnerId, workId, executionScheduleId, contractId }`

| `targetType` | 渡す ID | 使いどころ |
|---|---|---|
| `PARTNER` | `partnerId` | 取引先全体の取り決め・案内など、どの契約にも入らないもの |
| `CONTRACT` | `contractId` | 見積書・契約書・注文書。見積の段階では下書きの契約を作って関連づける([contracts.md](contracts.md) の「見積書・契約書」) |
| `WORK` | `workId` | 作業の仕様書・図面・定期の見積 |
| `EXECUTION` | `workId` と `executionScheduleId` | その日の作業報告の写真・報告書 |

- 作業実施の ID は実施予定の `id`(定期は `作業の ID-日付` の形、スポットは `作業の ID-実施日の id` の形で日付を動かしても変わらない)。`workId` と食い違うと `INVALID_TARGET`
- 1 つのファイルを複数の先に関連づけてよい(契約と作業の両方など)。関連づけを外してもファイルは残る
- 契約への関連づけも、契約を取引先の組織と共有していれば「取引先と共有」にできる(下の「取引先の組織に届ける」)。取引先への関連づけは組織の中だけ
- 前は見積書を取引先(`PARTNER`)に関連づけていた。取引先に関連づけてある見積書はそのまま読める。受注した契約に写すときは、同じファイルを契約にも関連づける(`relateWorkFile`)

## 上げる

`uploadWorkFile(input: { fileBase64, fileName, contentType, description, relations })` → `{ result file { id } }`

- `fileBase64` は base64(data URL も可)。**1 ファイル 10MB まで。** `contentType` を省くと拡張子から決める。HTML・SVG・XML・スクリプトは受け付けない
- `description` は一行の説明(500 文字まで)。**中身を読んで、後から探せる言葉で付ける**(「○○ビル 2026年12月 定期清掃の見積 税込 33,000円」など)。検索はファイル名と説明にかかる
- `relations` に関連づける先を並べる。上げると同時に関連づく
- 同じ中身を二重に上げても置き場は 1 つで済む(記録は別々にできる)。同じものを上げ直さないよう、先に `workFiles` で確かめる
- 結果は `result`(`SUCCESS` / `INVALID_CONTENT` / `TOO_LARGE` / `INVALID_FILE_NAME` / `UNSUPPORTED_TYPE` / `INVALID_TARGET` / `TARGET_NOT_FOUND` / `STORAGE_NOT_CONFIGURED`)

base64 は大きいので、MCP のツールではなく `bm_next_graphql.py` に変数のファイル(`--vars @file`)で渡す。

```sh
python3 - 見積書.pdf partner-id "○○ビル 定期清掃の見積" > /tmp/upload-vars.json <<'PY'
import base64, json, os, sys
path, partner, description = sys.argv[1:4]
print(json.dumps({"i": {
    "fileBase64": base64.b64encode(open(path, "rb").read()).decode(),
    "fileName": os.path.basename(path),
    "description": description,
    "relations": [{"targetType": "PARTNER", "partnerId": partner}],
}}))
PY
python3 $BM/bm_next_graphql.py 'mutation($i: UploadWorkFileInput!) { uploadWorkFile(input: $i) { result file { id fileName size } } }' --vars @/tmp/upload-vars.json
rm /tmp/upload-vars.json
```

何枚もの写真をまとめて上げるときは、1 枚ずつ同じように呼ぶ。先に枚数と関連づける先をユーザーに見せて確認する。

## 探す・読む

- `workFiles(target: { targetType: WORK, workId: "..." }, first: 50)`: その先に関連づいたもの。新しい順
- `workFiles(text: "見積", first: 50)`: ファイル名・説明で探す(`target` と一緒に使ってもよい)
- `workFile(id:)` で 1 つ。`relations { targetType partnerId workId executionScheduleId relatedAt }` で関連づけ先を見る
- `workFiles(unresolvedOnly: true) { id fileName isUnresolved uploadedAt originPartner { name } relations { workId executionScheduleId } }`: 取引先から届いて、自分に「未対応」の印が付いているもの(下の「対応済みにする」)
- `workFiles(receivedOnly: true)`: 取引先から作業・作業実施に届いたもの(対応済みを含む)。`relations { workName schedule { year month day } }` で、どの作業のいつの実施かが分かる
- `workFiles(unresolvedByAnyone: true) { ... unresolvedMembers { name } }`: 窓口のだれかに印が残っているもの。`resolution { member { name } at }` は、対応済みにした人と時刻
- 中身は `contentUrl`(10 分で切れる署名付き URL)から認証なしで落とす。社外に渡すものではない

## 直す・関連づける・外す・消す

- `updateWorkFile(input: { id, fileName, description })`: 渡した項目だけ変わる。`description: ""` で説明を消す
- `relateWorkFile(input: { fileId, target })` / `unrelateWorkFile(input: { fileId, target })`
- `deleteWorkFile(id:)`: 消すと、そのファイルの共有リンクもすべて取り消される。**消す前にユーザーに確認する**
- 結果の `result` が `FILE_NOT_FOUND` なら、ファイルが無いか消してある

## 取引先の組織に届ける(取引先と共有)

元請けや協力会社もビルメンNEXT を使っていて、作業を組織間で共有している(`organizationLinks` でつながり、作業を共有した・受け取った)なら、ファイルもその作業を通して相手の組織に届けられる。

`setWorkFileSharing(input: { fileId, target, sharing: SHARED_WITH_PARTNERS })` → `{ result file { id } }`

- `target` は作業(`WORK`)・作業実施(`EXECUTION`)・契約(`CONTRACT`)。取引先(`PARTNER`)への関連づけは共有にできない(`INVALID_TARGET`)。関連づいていなければ、関連づけてから共有にする
- 届く先は、その作業でつながった相手すべて(作業の共有先と、受け取った作業の送り元)。**顧客だけに届けるなら `sharing: SHARED_WITH_CLIENT`**(協力会社には届かない。作業と作業実施だけで使え、契約では `INVALID_TARGET`)。実施の報告書を月ごとにまとめて顧客に提出するときは [submissions.md](submissions.md)。作業実施は、相手の側の同じ日の実施に関連づいて届く。契約は、契約を共有している相手の側の契約(共有した契約なら届け先、届いた契約なら送り元)に関連づいて届く([contracts.md](contracts.md) の「取引先の組織と共有する」)。契約の共有が続いていないあいだは届かず、共有を始めたときに届く。届くまで数秒〜数十秒かかる
- 上げると同時に共有にするなら `uploadWorkFile` の `shareWithPartners: true`(作業・作業実施・契約への関連づけが共有になる)
- **ファイルの提出を「自動」にした作業では、作業実施に関連づけるだけで、すぐ顧客に届く。** 上げる前に `work(id) { clientSubmission { file { mode } } }` を見る。`AUTOMATIC` なら、顧客に渡してよいファイルかをユーザーに確認し、社内用のファイルは `uploadWorkFile` の `reportsToClient: false` で上げる([submissions.md](submissions.md))
- 届いたファイルは相手の組織のもの。`sharing: INTERNAL` に戻したり、関連づけを外したり、ファイルを消したりしても、相手には残り「送り元が取り下げた」と出る。**共有にする前に、ファイルと届く先(どの作業か)をユーザーに確認する**
- 届いたファイルは `workFile { origin { receivedAt withdrawnAt } originPartner { name } }` で分かる。`relations { sharing fromOrigin withdrawnAt }` で、どの関連づけが共有中か・届いたものか・取り下げられたかが分かる
- 届いたファイルを、さらに別の取引先に渡すかは受け取った側が決める(同じく `setWorkFileSharing`)。送り元の組織へは送り返さない

## 対応済みにする

取引先から届いたファイルには、届いた時点の窓口(決め方は会話と同じ。[messages.md](messages.md) の「窓口」)のうち、ファイルを読める人に「未対応」の印が付く。画面や API で読んでも消えない。印は共通で、だれか 1 人が解除すると全員の分が消える。契約だけに届いたファイルには付かない。

`resolveWorkFiles(input: { fileIds })` → `{ result resolvedFileIds }`

- ファイルを読める人なら、印が付いていなくても解除できる。**ほかの人の印も消える**ので、ほかの人が対応中でないかも確かめる。相手には伝わらない。一度に 200 個まで
- **ユーザーが対応を決めたあとに解除する。** 読んで要約しただけでは解除しない。まとめて解除するときは、対象の一覧をユーザーに見せて確かめる
- 届いた報告書を顧客に提出しても、印は自動では消えない。提出が済んだら、続けて解除してよいかを確かめる
- 「未対応のものを見せて」と聞かれたら、会話(`workConversations(unresolvedOnly: true)`)も一緒に確かめる
- `result` が `MEMBER_SESSION_REQUIRED` なら、本人としての操作でない(`--act-as` では解除できない)。`TOO_MANY` なら数を分ける

## 社外に渡す

`createWorkFileShareLink(input: { fileId, expiresInDays, purpose, recipient })` → `{ result link { id url expiresAt } }`

- 渡し方の決まりは共有ファイルと同じ([shared-files.md](shared-files.md) の「渡す」): 相手ごとに 1 本、期限は 1〜30 日、**発行する前にファイル・相手・期限をユーザーに確認する**、`url` は相手あての本文にだけ入れる
- 取り消しは `revokeWorkFileShareLink(token: <link.id>)`。発行したリンクは `workFile(id:) { links { ... } }` で見られる
