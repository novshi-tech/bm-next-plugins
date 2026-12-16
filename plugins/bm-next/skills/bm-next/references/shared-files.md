# 共有ファイルと共有リンク

組織のファイルをビルメンNEXT に置き(`uploadSharedFile`)、社外の人に期限付きのリンク(`createFileShareLink`)で渡す。リンクはログインなしで開ける。LINE で写真やファイルを送るときの添付も、この共有ファイルを使う([line.md](line.md) の「添付を送る」)。各フィールドの型は [schema.md](schema.md) の `## mutation uploadSharedFile`、`## type SharedFile`、`## type FileShareLink` などを見る。

## 必要なスコープ

| 操作 | スコープ |
|---|---|
| 読む(`sharedFiles`、`sharedFile`、`links`、`contentUrl`) | `platform.shared-file.read` |
| 置く・消す・リンクの発行と取り消し | `platform.shared-file.write`(社外公開になる) |

組み込みのオーナーのロールには両方入っている。

## 置く

`uploadSharedFile(input: { fileBase64, fileName, contentType, previewBase64, previewContentType })`

- `fileBase64` は base64(data URL も可)。**1 ファイル 10MB まで。** `contentType` を省くと拡張子から決める
- HTML・SVG・XML・スクリプトは受け付けない(`UNSUPPORTED_TYPE`)
- `previewBase64` は LINE で画像・動画を送るときのプレビュー(JPEG / PNG、1MB まで)。1MB を超える画像を LINE で送るなら付ける。Pillow で長辺 1024px 程度に縮めて JPEG にする
- 結果は `result`(`SUCCESS` / `INVALID_CONTENT` / `TOO_LARGE` / `INVALID_FILE_NAME` / `UNSUPPORTED_TYPE` / `INVALID_PREVIEW` / `STORAGE_NOT_CONFIGURED`)と `file { id }`

base64 は大きいので、MCP のツールではなく `bm_next_graphql.py` に変数のファイル(`--vars @file`)で渡す。

```sh
python3 -c 'import base64, json, os, sys; print(json.dumps({"i": {"fileBase64": base64.b64encode(open(sys.argv[1], "rb").read()).decode(), "fileName": os.path.basename(sys.argv[1])}}))' 報告書.pdf > /tmp/upload-vars.json
python3 $BM/bm_next_graphql.py 'mutation($i: UploadSharedFileInput!) { uploadSharedFile(input: $i) { result file { id fileName size } } }' --vars @/tmp/upload-vars.json
rm /tmp/upload-vars.json
```

## 渡す

`createFileShareLink(input: { fileId, expiresInDays, purpose, recipient })` → `{ result link { id url expiresAt } }`

- **渡す相手ごとに 1 本発行する。** 相手ごとに取り消せて、誰が開いたかが分かる
- 期限は 1〜30 日(既定 30 日。範囲外の値は 1〜30 日に丸められる)。`purpose`(`email` など)と `recipient`(メールアドレスなど)はメモ
- `result` が `FILE_NOT_FOUND` ならファイルが無いか消してある。`MEMBER_SESSION_REQUIRED` なら、なりすまし中や `--act-as` からは発行できない。本人のキーで発行する
- **発行する前に、ファイル・相手・期限をユーザーに確認する。** 発行した時点で、ログインなしで開けるリンクができる
- `url` を本文に入れてメールなどで送る。`url` とリンクの `id`(トークンそのもの)は、渡す相手あての本文以外に貼らない
- 確認で断られたときや結局送らなかったときは、`revokeFileShareLink` で取り消す
- 取り消しは `revokeFileShareLink(token: <link.id>)`。ファイルを消す(`deleteSharedFile(id:)`)と、そのファイルのリンクはすべて開けなくなる

例: 「協力会社から届いた報告書を、○○ビルの管理会社に共有して」→ 報告書を `uploadSharedFile` で置く → 報告書・担当者・期限をユーザーに確認する → 担当者ごとに `createFileShareLink`(`purpose: "email"`、`recipient` にアドレス)→ メールの下書きに `url` を入れて、送る前にもう一度ユーザーに見せる。

## 確かめる

`sharedFiles(first:)` で新しい順の一覧、`sharedFile(id:)` で 1 つ。`links { id url purpose recipient expiresAt revokedAt lastAccessedAt accessCount isUsable }` で、リンクごとに開かれたかを見る(`accessCount` は 1 分より短い間隔の分をまとめて数える)。`contentUrl` は中身を読む 10 分の URL(社外に渡すものではない)。
