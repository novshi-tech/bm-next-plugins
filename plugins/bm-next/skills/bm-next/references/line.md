# LINE 公式アカウントの送受信

ビルメンNEXT は、組織ごとの LINE 公式アカウントのやりとりの原本を持つ。LINE は過去の会話を API で返さないので、ビルメンNEXT に残ったものが唯一の原本になる。ここでは、それを読む・送る・LINE の友だちをメンバーに結ぶ手順をまとめる。各フィールドの型は [schema.md](schema.md) の `## query lineEvents`、`## mutation sendLineMessage`、`## type LineEvent` などを見る。

## しくみ

- **公式アカウントは組織ごとに別。** 対象の組織は API キー(セッション)で決まる。引数で組織は選ばない。
- **受信**: LINE の Webhook(`POST /api/line/webhook/{organizationId}`)が、届いたイベント(メッセージ・友だち追加・ブロック・postback など)を全部保存する。署名は組織のチャネルシークレットで確かめる。LINE の再送は同じ ID になり、二重には残らない。相手の表示名と、連携しているメンバーは取れたときだけ付く。
- **送信**: `sendLineMessage` で送ったものは、原本に `OUTBOUND` として残る。**LINE の管理画面(LINE Official Account Manager)から返した分は Webhook に来ないので、原本に残らない。** 会話の記録を揃えたいときは、ここから送る。
- 原本の 1 件は `LineEvent`。`direction`(`INBOUND` / `OUTBOUND`)、`type`(`message` / `follow` / `unfollow` / `postback` など)、`sourceType`(`user` / `group` / `room`)、`lineUserId`、`groupId`、`messageType`(`text` / `image` / `sticker` / `file` など)、`text`、`quotedMessageId`(引用返信の元)、`postbackData`、`fileName`、`occurredAt`(LINE 上の時刻)、`receivedAt`(保存した時刻)、`cursor`、`displayName`、`memberId` / `memberName`(連携しているメンバー)、`sentByMemberId`(送ったメンバー)、`contentUrl`(受信した画像・ファイルの中身。下の「受信した写真・ファイルを取ってくる」)。
- 受信した画像・動画・音声・ファイルの中身は、Webhook のときにビルメンNEXT の保存先(Azure Blob)に取っておく。`contentUrl` で読める。

## 必要なスコープ

| 操作 | スコープ |
|---|---|
| 読む(`lineEvents`、`lineConversation`、`lineTalks`、`lineTalk`、`personConversations`、`personConversation`、`contentUrl`)と、対応済みにする(`resolvePersonConversation`) | `platform.line-message.read`(友だちの表示名と本文を含む) |
| 送る(`sendLineMessage`、`lineBroadcastRecipients`、`sendLineBroadcast`) | `platform.line-message.send`(社外に届く。push は月のメッセージ数を消費する)。添付を付けて送るにも `platform.shared-file.write` が要る(無いと `result` ではなく GraphQL のエラー `AUTH_NOT_AUTHORIZED` で返る) |
| 連携(`lineLinkCandidates`、`linkLineAccountFromMessage`、`issueLineLinkCode`、`unlinkLineAccount`) | `platform.member.line-link.write` |
| 公式アカウントの名前の確認(`myOrganizationLineBotInfo`) | `platform.organization.read` |
| 清掃員用リッチメニューの確認(`myOrganizationLineStaffRichMenu`) | `platform.organization.read` と `platform.member.read` |

組み込みのオーナーのロールにあるのは連携のスコープだけで、**読む・送るのスコープは入っていない。** 使うときは、それを付けたロールをビルメンNEXT で作ってキーの持ち主に割り当ててもらう。まず `myScopes` で確かめる。

## 読む

差分読みは `lineEvents`。保存の順(`cursor` の順)に返す。前回の `endCursor` を `after` に渡すと続きから読める。`after` を省くと `since`(日時)以降から、両方省くと最初から。`first` は既定 100、最大 500。`hasMore` が `true` のあいだ続ける。

```sh
python3 $BM/bm_next_graphql.py 'query($after: String, $since: DateTime) {
  lineEvents(after: $after, since: $since, first: 200) {
    events { id direction type sourceType lineUserId groupId messageType text displayName memberName occurredAt }
    endCursor hasMore
  }
}' --vars '{"since": "2026-11-26T00:00:00Z"}'
```

`lineEvents` は `{ results, continuationToken }` の形ではないので、`bm_next_all.py` は使えない。全部要るときは、`endCursor` を `after` に入れて `hasMore` が `false` になるまで `bm_next_graphql.py` を繰り返し、`endCursor` を保存して次回の続きに使う。

1 人の友だちとのやりとりは `lineConversation(lineUserId:, last:)`。**新しい順**に返す(`last` は既定 100、最大 500)。返信の前に、直近の流れを確かめるのに使う。

```sh
python3 $BM/bm_next_graphql.py 'query($u: String!) { lineConversation(lineUserId: $u, last: 20) { direction messageType text occurredAt sentByMemberId } }' --vars '{"u": "U0123..."}'
```

## 人との会話と「未対応」の印

`personConversations` は、LINE のやりとりを相手 1 人(グループ・トークルームは 1 つ)ごとにまとめた一覧。最後のメッセージの新しい順。`receivedOnly: true` を付けると、画面の「受信」に並ぶものと同じになる。「LINE で返信していない人は?」はこれで答える。

- 引数は `unresolvedOnly`(未対応だけ)、`receivedOnly`(相手から届いたことのあるものだけを、最後に届いた順に。こちらから送っただけの相手を除く)、`search`(相手の名前・LINE の表示名・管理番号の一部)、`first`(既定 50、最大 500)。1 つだけ読むのは `personConversation(id:)`。
- `id` は `line:` と相手の ID をつないだもの。`to` を `lineTalk(to:)` に渡すと中身が読め、`sendLineMessage(to:)` に渡すと返信できる。
- **未対応の印(`isUnresolved`)は組織で共通。** 相手からメッセージが届くと付き、だれか 1 人が `sendLineMessage` で返信するか、対応済みにすると、全員の分が消える。一斉送信(`sendLineBroadcast`)では消えない。
- 送受信の直後は、一覧への反映に数秒かかることがある。
- 対応済みにするのは `resolvePersonConversation(input: { id, upTo })`。`upTo` には、読んだ `lastMessage.cursor` を渡す。そのあとに届いたメッセージは未対応のまま残る。**全員の「受信」から消えるので、相手と最後のメッセージをユーザーに見せて確かめてから呼ぶ。** 結果の `MEMBER_SESSION_REQUIRED` は、なりすまし中や `--act-as` で呼んだとき。
- `lastMessage` は送受信のどちらも含む最後のメッセージ、`lastInbound` は相手から最後に届いたもの(一度も届いていなければ null)。
- だれがいつ対応したかは `resolution` に残る。

```sh
python3 $BM/bm_next_graphql.py '{ personConversations(unresolvedOnly: true) { id to displayName member { name } lastMessage { cursor direction preview at } } }'
python3 $BM/bm_next_graphql.py 'mutation($id: String!, $upTo: String!) { resolvePersonConversation(input: { id: $id, upTo: $upTo }) { result isUnresolved } }' --vars '{"id": "line:U0123...", "upTo": "<lastMessage.cursor>"}'
```

画面は作業管理の `https://works.bm-next.ai/received`、1 人のトークは `/received/line/{to}`。

## 受信した写真・ファイルを取ってくる

`messageType` が `image` / `video` / `audio` / `file` のイベントは、`contentUrl` に中身を読む URL が付く。「LINE で送られてきた写真をメールで○○さんに送って」のような依頼は、これで落としてから、メールのスキル(Gmail・Outlook)で**添付して**送る。

- `contentUrl` は読み取り専用の署名付き URL(SAS)で、**発行から 10 分で切れる**。必要になったときに `lineEvents` / `lineConversation` / `lineTalk` を読み直して取り、すぐ落とす。URL を保存したり、メールの本文に貼ったりしない(10 分で開けなくなるうえ、それまでは URL を知る人なら誰でも開ける)。
- URL の先はビルメンNEXT ではなく Azure Blob(`stbmnextprod.blob.core.windows.net`)。ゲートウェイを通さず、**認証ヘッダーを付けずに**そのまま GET する(ゲートウェイのトークンを付けて送らない)。
- 中身のないメッセージ(テキストなど)や、LINE からもう取れなかったものは `null`。ファイルの名前は `fileName`(画像には無いので、`occurredAt` などから付ける)。種類はダウンロードの `Content-Type` を見る。1 件 50MB まで。
- 落とした写真は社外の人の写真のことがある。送り先と添付するものは、送る前にユーザーに確かめる。
- 環境のネットワークでこのホストが許可されていないと、ダウンロードが 403 などで失敗する。そのときは、ホストの許可をユーザーに頼む(ほかの経路で回り道しない)。

```sh
# 1 人の友だちから届いた直近の画像の URL を取る
python3 $BM/bm_next_graphql.py 'query($u: String!) { lineConversation(lineUserId: $u, last: 20) { id direction messageType fileName occurredAt contentUrl } }' --vars '{"u": "U0123..."}'
# 10 分以内に、認証なしで落とす
curl -sSf -o photo.jpg "<contentUrl>"
```

トークの一覧は `personConversations`(上の「人との会話と「未対応」の印」)、1 つのトーク(友だちとの 1 対 1 か、グループ・トークルーム)を新しい順に読むのは `lineTalk(to:, last:, before:)`。`to` は友だちの userId か groupId で、`before` に `cursor` を渡すとそれより前を読む。グループに送られてきた写真を探すときは、`lineTalk` に groupId を渡す。

## 送る

`sendLineMessage(to:, text:, retryKey:, attachments:)` で、テキストと添付を 1 回の push で送る(月の送信数は 1 回分)。

- `to` は LINE の ID。友だちは `U` で始まる userId(`lineEvents` の `lineUserId`)、グループは `C`、トークルームは `R` で始まる ID(`groupId`)。メンバー ID やメールアドレスでは送れない。メンバー宛てなら、`lineEvents` の `memberId` か、メンバーの LINE の識別子(`members` の `identifiers` にある `... on LineIdentifier { lineUserId }`)から userId を引く。
- `text` は 5000 文字まで。添付があれば省ける。スタンプ・ボタンは送れない。添付は下の「添付を送る」。
- `retryKey` には UUID を 1 つ作って渡す。通信が切れて同じ送信をやり直すときは**同じ値**を使えば、二重に届かない。新しい送信には新しい値。
- **送る前に、宛先(相手の表示名か連携メンバーの名前)・本文・添付(ファイル名)をユーザーに見せて確認を取る。** 相手には組織の公式アカウントからのメッセージとして届き、取り消せない。
- 結果の `result` で成否を見る(エラーではなく enum で返る):

| result | 意味と対処 |
|---|---|
| `SUCCESS` | 送れた。`messageId`(LINE の送ったメッセージの ID)、`eventId`(原本の ID)、`sentAt` が付く |
| `INVALID_RECIPIENT` | `to` が LINE の ID の形でない |
| `INVALID_TEXT` | 本文が 5000 文字を超えるか、本文も添付もない |
| `CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED` | 組織にチャネルアクセストークンが未設定。組織の管理者に設定してもらう |
| `ENCRYPTION_NOT_CONFIGURED` | サーバー側の設定不備。ビルメンNEXT の運用に伝える |
| `MEMBER_SESSION_REQUIRED` | なりすまし中や `--act-as` では送れない。本人のキーで送る |
| `LINE_REJECTED` | LINE が拒否(ブロックされた・友だちでない・月の上限超過など)。同じ `retryKey` で送信済みのやり直しは、ふつう `SUCCESS` で返る。やり直さず、ユーザーに伝える |
| `LINE_UNAVAILABLE` | LINE に届かなかった。**同じ `retryKey`** で少し待ってやり直す |
| `INVALID_ATTACHMENT` | 添付が送れない(共有ファイルが無い・消した、同じ添付を重ねた、本文と合わせて 5 通を超える、1MB を超える画像にプレビューが無い) |

```sh
python3 $BM/bm_next_graphql.py 'mutation($to: String!, $text: String!, $key: UUID) {
  sendLineMessage(to: $to, text: $text, retryKey: $key) { result messageId eventId sentAt }
}' --vars "{\"to\": \"U0123...\", \"text\": \"明日の作業は9時からです。\", \"key\": \"$(python3 -c 'import uuid; print(uuid.uuid4())')\"}"
```

### 添付を送る

写真やファイルは、先に共有ファイルとして置き([shared-files.md](shared-files.md) の `uploadSharedFile`)、その `id` を `attachments` に並べる。本文と合わせて 5 通まで。

- 画像(JPEG / PNG)は LINE の画像としてそのまま届く。1MB を超える画像は、置くときにプレビュー(`previewBase64`)を付ける
- MP4 は、プレビューを付けて置けば動画として届く。プレビューが無ければ、ほかのファイルと同じカードで届く
- それ以外(PDF・Excel など。LINE はファイルを送れない)は、ファイル名と「開く」ボタンのカードで届く。中身は 30 日間開ける共有リンク
- 添付ごとに、その相手あての共有リンク(`purpose: line`、30 日)が自動で発行される。画像・動画もこのリンクで配るので、期限切れ・取り消し・`deleteSharedFile` のあとは LINE でも開けなくなることがある。送ったものは原本に `messageType`(`image` / `video` / `file`)と `sharedFileId` 付きで残る
- 受信した写真を別の友だちに転送するなら、`contentUrl` から落として `uploadSharedFile` で置き直し、`attachments` に入れる。**他人から届いた写真を別の相手に渡すことになるので、写真と相手をユーザーに確認してから送る**

```sh
python3 $BM/bm_next_graphql.py 'mutation($to: String!, $text: String, $att: [String!], $key: UUID) {
  sendLineMessage(to: $to, text: $text, attachments: $att, retryKey: $key) { result messageId eventId sentAt }
}' --vars "{\"to\": \"U0123...\", \"text\": \"作業報告書です。\", \"att\": [\"<共有ファイルの id>\"], \"key\": \"$(python3 -c 'import uuid; print(uuid.uuid4())')\"}"
```

送れたら、トピック索引で追っている件なら `topic-index` スキルの送信の記録(`record_sent`)を付ける。`sent_ref` には `messageId` を使う。

## 一斉送信(連携済みのメンバーに同じメッセージを送る)

「清掃員みんなに年末年始の予定を LINE で送って」のように、同じメッセージを何人かに送るときは `sendLineBroadcast` を使う。宛先は **LINE を連携したメンバー**だけ(公式アカウントの友だち全員への配信はしない)。中身は 1 人ずつの `sendLineMessage` と同じで、送ったものはそれぞれのトークに `OUTBOUND` として残り、添付の共有リンクも相手ごとに発行される。

1. 宛先になれるメンバーを `lineBroadcastRecipients` で見る(`memberId`、`name`、`managementNo`、`lineUserId`)。組織の LINE Login チャネルで LINE を連携していて、アーカイブされていない人。管理番号・名前の順。LINE Login チャネルが未設定なら空。
2. ユーザーの言う範囲(「全員」「現場の人」「○○さんと△△さん」など)を、この一覧のメンバーに当てはめる。ロールや担当で絞るときは、`members` などで確かめてから選ぶ。一覧にいない人(LINE 未連携)は送れないので、その人の名前をユーザーに伝える。
3. **送る前に、宛先の人数と名前・本文・添付(ファイル名)をユーザーに見せて確認を取る。** 相手には組織の公式アカウントから届き、取り消せない。月の送信数は**宛先の人数分**使う(1 人に本文と添付 5 通までで 1 回)。
4. `sendLineBroadcast(memberIds:, text:, retryKey:, attachments:)` で送る。`memberIds` は 200 人まで、重複なし。`text` と `attachments` の決まりは `sendLineMessage` と同じ。添付を付けるには `platform.shared-file.write` も要る。
5. 結果を見て、送れた人数と、送れなかった人と理由をユーザーに伝える。

```sh
python3 $BM/bm_next_graphql.py '{ lineBroadcastRecipients { memberId name managementNo } }'
python3 $BM/bm_next_graphql.py 'mutation($ids: [String!]!, $text: String, $key: UUID) {
  sendLineBroadcast(memberIds: $ids, text: $text, retryKey: $key) {
    result sentCount failedCount deliveries { memberId memberName result sent }
  }
}' --vars "{\"ids\": [\"<memberId>\", \"<memberId>\"], \"text\": \"年末年始は12/29〜1/3がお休みです。\", \"key\": \"$(python3 -c 'import uuid; print(uuid.uuid4())')\"}"
```

全体の `result`:

| result | 意味と対処 |
|---|---|
| `SUCCESS` | 全員に送れた |
| `PARTIALLY_FAILED` | 送れなかった人がいる。`deliveries` の `sent: false` の人の `result`(下)を見る |
| `INVALID_RECIPIENTS` | `memberIds` が空・200 人超え・重複 |
| `INVALID_TEXT` / `INVALID_ATTACHMENT` | `sendLineMessage` と同じ |
| `MEMBER_SESSION_REQUIRED` | なりすまし中や `--act-as` では送れない |
| `LINE_LOGIN_NOT_CONFIGURED` | 組織の LINE Login チャネルが未設定(メンバーと LINE の連携がない) |
| `CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED` / `ENCRYPTION_NOT_CONFIGURED` | `sendLineMessage` と同じ。1 人目で分かった時点で止め、**誰にも送っていない** |

`deliveries` は `memberIds` の順に 1 人ずつ。`result` は `sendLineMessage` の結果と同じ値に、`NOT_LINKED`(LINE を連携していない・アーカイブされたメンバー。送っていない)が加わる。

**送れなかった人への送り直し**: `LINE_UNAVAILABLE` の人だけを `memberIds` に入れ、**同じ `retryKey`** で `sendLineBroadcast` を呼ぶ。人ごとのキーは一斉送信のキーと相手から決まるので、もし届いていた人を含めてしまっても二重には届かない。`LINE_REJECTED`(ブロックなど)と `NOT_LINKED` は送り直さず、ユーザーに伝える。本文や添付を変えたら、新しい `retryKey` にする。

トピック索引で追っている件なら、送れた人ごとに `record_sent` を付ける(`sent_ref` には、その人のトークの原本を `lineTalk` で読んで `messageId` を使う)。

## LINE の友だちをメンバーに結ぶ

結ぶと、その LINE アカウントで LIFF(清掃員などのアプリ)にパスワードなしでサインインでき、原本の `memberId` / `memberName` にも出る。方法は 2 つ。

1. **話しかけてきた人から選ぶ**: `lineLinkCandidates(first:)` で、公式アカウントに最近話しかけてきて、まだ誰にも結ばれていない友だち(`lineUserId`、`displayName`、`lastMessage`、`lastMessageAt`、`messageCount`)を新しい順に見る。本人確認(対面など)をユーザーが済ませたうえで、`linkLineAccountFromMessage(input: { memberId, lineUserId })` で結ぶ。公式アカウントに実際にメッセージを送ってきた相手しか結べない。
2. **連携コードを渡す**: `issueLineLinkCode(input: { memberId })` で、本人に渡す `liffUrl`(とコード、`expiresAt`)を作る。本人が LINE で開くと結ばれる。

外すのは `unlinkLineAccount(input: { memberId })`。どれもメンバーの認証にかかわるので、実行前に対象のメンバーと LINE の相手をユーザーに確認する。`linkLineAccountFromMessage` の主な結果: `LINE_USER_NOT_FOUND`(その相手からのメッセージがない)、`LINE_ACCOUNT_ALREADY_LINKED`(別のメンバーに結ばれている)、`MEMBER_ALREADY_LINKED`(先に外す)、`RETRY_LATER`(少し待って再試行)。

## 組織の LINE の設定

`myOrganization { settings { line { loginChannelId liffId messagingChannelId staffRichMenuId hasChannelAccessToken hasChannelSecret } } }` で設定の有無を、`myOrganizationLineBotInfo { result displayName basicId }` で公式アカウントの名前と ID を確かめられる。送れない・届かないときの切り分けに使う。

清掃員用リッチメニュー(トーク画面の下の「作業報告」)は API で作るので、LINE の Official Account Manager には出ない。`myOrganizationLineStaffRichMenu { result richMenuId imageDataUrl memberLimitExceeded members { memberId name managementNo state shouldShow } }` で、LINE に登録された画像(`imageDataUrl`、data URL)と、LINE を連携したメンバーそれぞれにメニューが出ているかを LINE に問い合わせて確かめられる。`state` は `ATTACHED`(出ている)、`NO_MENU`(出ていない。作業報告のリンクを一度開くか、連携をやり直すか、`applyLineStaffRichMenu` で出る)、`OTHER_MENU`(作り直す前の古いメニュー)、`UNKNOWN`(LINE に確かめられなかった)。`result` が `NOT_SET_UP` ならまだメニューが無い、`LINE_REJECTED` ならトークンが無効かメニューが LINE から消えている。1 回に確かめるのは 300 人まで(超えたら `memberLimitExceeded`)。画像は大きいので、要らなければ `imageDataUrl` を省く。

メニューを出す相手はロールで絞れる(`settings { line { staffRichMenuRoleIds } }`。空なら絞らず、連携・ログインしたメンバー全員)。絞っているときは、ロールの付け外し・アーカイブ・連携・ブロック解除で、その人のメニューが自動で付いたり外れたりする。`shouldShow` は設定どおりなら出る人か。`state` と食い違う人がいれば、`applyLineStaffRichMenu { result shownCount hiddenCount }` で連携済みの全員をまとめて設定に合わせる(LINE が受け付けてから数秒で反映)。ロールの設定は `updateLineStaffRichMenuRoles(input: { roleIds: [...] })`(置き換え。これだけでは今のメンバーのメニューは変わらない)。保存する前に、`myOrganizationLineStaffRichMenu(roleIds: [...])` で、その設定なら誰に出るか(`shouldShow`)を設定を変えずに確かめられる(空の配列なら全員、省略すると保存済みの設定)。**どちらもメンバーの LINE の画面が変わる操作なので、対象の人数を伝えてユーザーに確かめてから呼ぶ**。`platform.organization.write` が要る。ロールで絞るのはメニューの表示だけで、作業報告を使えるかは別の設定(機能フラグ)で決まる。

チャネルの ID の設定(`updateOrganizationLineSettings`)、チャネルアクセストークンとシークレット(`updateOrganizationLineSecrets`)、清掃員用リッチメニュー(`setUpLineStaffRichMenu`)は組織の管理者の作業。**トークンとシークレットは Claude が受け取って設定しない**(会話に残る)。ユーザーにビルメンNEXT の画面で設定してもらう。
