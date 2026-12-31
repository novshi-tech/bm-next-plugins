# ビルメンNEXT GraphQL リファレンス

自動生成: `plugins/bm-next/tools/gen-reference.py`(元: ビルメンNEXT の GraphQL スキーマ)。
見出しは `## query <名前>`、`## mutation <名前>`、`## type <名前>`、`## input <名前>`、`## enum <名前>` の形。`grep -n '^## query works' references/schema.md` のように検索して、その節だけ読む。
一覧の結果は `{ results, continuationToken }` の形。次のページは `continuationToken` を `from` に渡す。

## query impersonationSessions

```graphql
impersonationSessions(organizationId: String actorMemberId: String actorOrganizationId: String includeEnded: Boolean): [ImpersonationSession!]!
```

必要な権限: System 組織の管理者のみ

## query currentImpersonationSession

```graphql
currentImpersonationSession: ImpersonationSession
```

必要な権限: 要認証

## query roles

```graphql
roles: [Role!]!
```

必要な権限: 組織に所属していること、スコープ `platform.role.read`

## query myAssignableRoles

```graphql
myAssignableRoles: [Role!]!
```

必要な権限: 組織に所属していること、スコープ `platform.member.role.assign`

## query role

```graphql
role(roleId: String!): Role!
```

必要な権限: 組織に所属していること、スコープ `platform.role.read`

## query featureFlags

```graphql
featureFlags: [FeatureFlag!]!
```

必要な権限: System 組織の管理者のみ

## query featureFlag

```graphql
featureFlag(featureFlagId: String!): FeatureFlag!
```

必要な権限: System 組織の管理者のみ

## query memberRoles

```graphql
memberRoles(memberId: String!): [MemberRole!]!
```

必要な権限: 組織に所属していること、スコープ `platform.member.read`

## query scopeMetadata

```graphql
scopeMetadata: [ScopeMetadata!]!
```

必要な権限: System 組織の管理者のみ

## query featureMetadata

```graphql
featureMetadata: [FeatureMetadata!]!
```

必要な権限: System 組織の管理者のみ

## query billingAccount

```graphql
billingAccount: BillingAccount
```

必要な権限: 要認証、スコープ `platform.billing.read`

## query subscriptions

```graphql
subscriptions: [Subscription!]!
```

必要な権限: 要認証、スコープ `platform.billing.read`

## query billingTerms

```graphql
billingTerms(productCode: ProductCode!): BillingTerms!
```

必要な権限: 要認証、スコープ `platform.billing.read`

## query licenseGrants

```graphql
licenseGrants(organizationId: String!): [LicenseGrant!]!
```

必要な権限: System 組織の管理者のみ

## query lineLinkCandidates

```graphql
lineLinkCandidates(first: Int): [LineLinkCandidate!]!
```

必要な権限: 組織に所属していること、スコープ `platform.member.line-link.write`

## query lineEvents

```graphql
lineEvents(after: String since: DateTime first: Int): LineEventsPage!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.read`

## query lineConversation

```graphql
lineConversation(lineUserId: String! last: Int): [LineEvent!]!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.read`

## query lineTalks

```graphql
lineTalks(first: Int): [LineTalkSummary!]!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.read`

## query lineTalk

```graphql
lineTalk(to: String! last: Int before: String): [LineEvent!]!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.read`

## query lineBroadcastRecipients

```graphql
lineBroadcastRecipients: [LineBroadcastRecipient!]!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.send`

## query myOrganizationLineBotInfo

```graphql
myOrganizationLineBotInfo: LineBotInfoPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.organization.read`

## query myOrganizationLineStaffRichMenu

```graphql
myOrganizationLineStaffRichMenu(roleIds: [String!]): LineStaffRichMenuPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.organization.read`、スコープ `platform.member.read`

## query oauthAuthorization

```graphql
oauthAuthorization(input: OAuthAuthorizationRequestInput!): OAuthAuthorizationResult!
```

必要な権限: 組織に所属していること

## query oauthClients

```graphql
oauthClients: [OAuthClient!]!
```

必要な権限: System 組織の管理者のみ

## query myOAuthGrants

```graphql
myOAuthGrants: [OAuthGrant!]!
```

必要な権限: 組織に所属していること

## query personConversations

```graphql
personConversations(unresolvedOnly: Boolean search: String first: Int receivedOnly: Boolean): [PersonConversationEntry!]!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.read`

## query personConversation

```graphql
personConversation(id: String!): PersonConversationEntry
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.read`

## query session

```graphql
session: Session
```

## query myOrganization

```graphql
myOrganization: Organization!
```

必要な権限: 組織に所属していること

## query myScopes

```graphql
myScopes: [String!]!
```

必要な権限: 要認証

## query myFeatureFlags

```graphql
myFeatureFlags: [String!]!
```

必要な権限: 要認証

## query myEntitlements

```graphql
myEntitlements: [ProductEntitlement!]!
```

必要な権限: 組織に所属していること

## query magicLinks

```graphql
magicLinks(memberId: String from: String count: Int): QueryResultOfMagicLink!
```

必要な権限: 要認証、スコープ `platform.magic-link.read`

## query myApiKeys

```graphql
myApiKeys(from: String count: Int): QueryResultOfApiKey!
```

必要な権限: 組織に所属していること、スコープ `platform.api-key.read`

## query members

```graphql
members(name: String from: String limit: Int): QueryResultOfMember!
```

必要な権限: 要認証、スコープ `platform.member.read`

## query member

```graphql
member(id: String!): Member!
```

必要な権限: 要認証、スコープ `platform.member.read`

## query pushNotificationPublicKey

```graphql
pushNotificationPublicKey: String
```

必要な権限: 組織に所属していること

## query myPushSubscriptions

```graphql
myPushSubscriptions: [PushSubscription!]!
```

必要な権限: 組織に所属していること

## query sharedFiles

```graphql
sharedFiles(first: Int): [SharedFile!]!
```

必要な権限: 組織に所属していること、スコープ `platform.shared-file.read`

## query sharedFile

```graphql
sharedFile(id: String!): SharedFile
```

必要な権限: 組織に所属していること、スコープ `platform.shared-file.read`

## query organizations

```graphql
organizations(search: String kind: OrganizationKind from: String first: Int): QueryResultOfOrganization!
```

必要な権限: System 組織の管理者のみ

## query contracts

```graphql
contracts(name: String direction: ContractDirection partnerId: String frequencies: [ScheduleFrequency!] statuses: [GenericEntityStatus!] from: String limit: Int): QueryResultOfContract!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query contract

```graphql
contract(id: String!): Contract!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query spotContracts

```graphql
spotContracts(state: SpotState! limit: Int): [Contract!]!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query billingMonth

```graphql
billingMonth(month: YearMonthInput!): BillingMonth
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query billings

```graphql
billings(month: YearMonthInput! direction: ContractDirection): [BillingGroup!]!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query billing

```graphql
billing(id: String!): Billing
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query worksWithoutContract

```graphql
worksWithoutContract(direction: ContractDirection!): [Work!]!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`、スコープ `works.work.read`

## query invoices

```graphql
invoices(issuedFrom: LocalDate issuedTo: LocalDate partnerId: String direction: ContractDirection minTotal: Long maxTotal: Long states: [InvoiceState!] number: String from: String limit: Int): QueryResultOfInvoice!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query invoice

```graphql
invoice(id: String!): Invoice
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query nextInvoiceNumber

```graphql
nextInvoiceNumber: NextInvoiceNumber!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query billingAdjustment

```graphql
billingAdjustment(contractId: String! month: YearMonthInput!): BillingAdjustment
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query myExecutionSchedules

```graphql
myExecutionSchedules(date: LocalDate!): [MyExecutionSchedule!]!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`

## query organizationLinks

```graphql
organizationLinks: [OrganizationLink!]!
```

必要な権限: 組織に所属していること、スコープ `works.partner-link.read`

## query organizationLinkInvitation

```graphql
organizationLinkInvitation(token: String!): OrganizationLinkInvitation
```

必要な権限: 組織に所属していること、スコープ `works.partner-link.read`

## query savedWorkFilters

```graphql
savedWorkFilters(target: SavedWorkFilterTarget!): [SavedWorkFilter!]!
```

必要な権限: 要認証、組織に所属していること

## query savedWorkFilterCounts

```graphql
savedWorkFilterCounts(month: YearMonthInput! target: SavedWorkFilterTarget): [SavedWorkFilterCount!]!
```

必要な権限: 要認証、組織に所属していること

## query savedWorkFilterExecutionSchedules

```graphql
savedWorkFilterExecutionSchedules(id: String! month: YearMonthInput! workName: String limit: Int): [ExecutionSchedule!]!
```

必要な権限: 組織に所属していること、スコープ `works.schedule.read`

## query savedWorkFilterBillings

```graphql
savedWorkFilterBillings(id: String! month: YearMonthInput! limit: Int): [Billing!]!
```

必要な権限: 組織に所属していること、スコープ `works.contract.read`

## query workActivities

```graphql
workActivities(workId: String! from: LocalDate! to: LocalDate! includeRetracted: Boolean! = false): [WorkActivity!]!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`、スコープ `works.activity.read`

## query overdueExecutions

```graphql
overdueExecutions(date: LocalDate! asOf: DateTime graceMinutes: Int! = 15): [OverdueExecution!]!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`、スコープ `works.activity.read`

## query workFiles

```graphql
workFiles(target: WorkFileTargetInput text: String first: Int unresolvedOnly: Boolean unresolvedByAnyone: Boolean receivedOnly: Boolean): [WorkFile!]!
```

必要な権限: 組織に所属していること、スコープ `works.file.read`

## query workFile

```graphql
workFile(id: String!): WorkFile
```

必要な権限: 組織に所属していること、スコープ `works.file.read`

## query workMessages

```graphql
workMessages(workId: String! yearMonth: YearMonthInput partnerId: String): [WorkMessage!]!
```

必要な権限: 組織に所属していること、スコープ `works.message.read`

## query workConversationTabs

```graphql
workConversationTabs(workId: String! yearMonth: YearMonthInput): [WorkConversationTab!]!
```

必要な権限: 組織に所属していること、スコープ `works.message.read`

## query workConversations

```graphql
workConversations(unreadOnly: Boolean @deprecated(reason: "Use unresolvedOnly.") unresolvedOnly: Boolean unresolvedByAnyone: Boolean yearMonth: YearMonthInput first: Int receivedOnly: Boolean): [WorkConversationEntry!]!
```

必要な権限: 組織に所属していること、スコープ `works.message.read`

## query workMessageRecipients

```graphql
workMessageRecipients(workId: String! partnerId: String): [WorkMessageRecipient!]!
```

必要な権限: 組織に所属していること、スコープ `works.message.read`

## query absences

```graphql
absences(from: String count: Int): QueryResultOfAbsence!
```

必要な権限: 要認証、スコープ `works.absence.read`

## query absencesByMonth

```graphql
absencesByMonth(year: Int! month: Int! memberId: String from: String count: Int): QueryResultOfAbsence!
```

必要な権限: 要認証、スコープ `works.absence.read`

## query partners

```graphql
partners(name: String from: String limit: Int): QueryResultOfPartner!
```

必要な権限: 要認証、スコープ `works.partner.read`

## query workTagKeys

```graphql
workTagKeys(includeRetired: Boolean): QueryResultOfWorkTagKey!
```

必要な権限: 要認証、スコープ `works.work-tag-key.read`

## query workTagKey

```graphql
workTagKey(id: String!): WorkTagKey!
```

必要な権限: 要認証、スコープ `works.work-tag-key.read`

## query works

```graphql
works(name: String frequencies: [ScheduleFrequency!] statuses: [GenericEntityStatus!] tagValues: [WorkTagValueInput!] from: String limit: Int): QueryResultOfWork!
```

必要な権限: 要認証、スコープ `works.work.read`

## query spotWorks

```graphql
spotWorks(state: SpotState! limit: Int): [Work!]!
```

必要な権限: 要認証、スコープ `works.work.read`

## query work

```graphql
work(id: String!): Work!
```

必要な権限: 要認証、スコープ `works.work.read`

## query executionMonths

```graphql
executionMonths: [ExecutionMonth!]!
```

必要な権限: 要認証、スコープ `works.execution-month.read`

## query executionMonth

```graphql
executionMonth(year: Int! month: Int!): ExecutionMonth
```

必要な権限: 要認証、スコープ `works.execution-month.read`

## query monthlyWorkStatuses

```graphql
monthlyWorkStatuses(year: Int! month: Int! showWithoutTodo: Boolean from: String count: Int): QueryResultOfMonthlyWorkStatus!
```

必要な権限: 要認証、スコープ `works.work.read`

## query monthlyWorkStatus

```graphql
monthlyWorkStatus(id: String!): MonthlyWorkStatus!
```

必要な権限: 要認証、スコープ `works.work.read`

## query assignment

```graphql
assignment(id: String!): Assignment!
```

必要な権限: 要認証、スコープ `works.assignment.read`

## query assignments

```graphql
assignments(assignmentFrameIds: [String!] workId: String worker: WorkerRefInput from: String limit: Int): QueryResultOfAssignment!
```

必要な権限: 要認証、スコープ `works.assignment.read`

## query worker

```graphql
worker(workerId: String! workerType: WorkerType!): IWorker
```

必要な権限: 要認証、スコープ `works.work.read`

## query workQuotaUsage

```graphql
workQuotaUsage: WorkQuotaUsage!
```

必要な権限: 要認証、スコープ `works.work.read`

## query nationalHolidays

```graphql
nationalHolidays(year: Int!): [NationalHoliday!]!
```

必要な権限: 要認証、スコープ `works.work.read`

## query workSubmissions

```graphql
workSubmissions(partnerId: String! yearMonth: YearMonthInput!): WorkSubmissionsPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.read`

## query workReportSubmissions

```graphql
workReportSubmissions(partnerId: String! yearMonth: YearMonthInput!): WorkReportSubmissionsPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.read`、スコープ `works.file.read`

## query workVisits

```graphql
workVisits(from: LocalDate! to: LocalDate! workerIds: [String!]): [WorkVisit!]!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`、スコープ `works.activity.read`

## query facilityReportTemplate

```graphql
facilityReportTemplate(facilityId: String!): FacilityReportTemplate
```

必要な権限: 要認証、スコープ `meter-reading.report.template.read`、機能フラグ `meter-reading.report.custom-template`

## query facilities

```graphql
facilities(status: GenericEntityStatus from: String limit: Int): QueryResultOfFacility!
```

必要な権限: 要認証、スコープ `meter-reading.facility.read`

## query facility

```graphql
facility(facilityId: String!): Facility
```

必要な権限: 要認証、スコープ `meter-reading.facility.read`

## query meters

```graphql
meters(facilityId: String! yearMonth: String! status: GenericEntityStatus from: String limit: Int): QueryResultOfMeter!
```

必要な権限: 要認証、スコープ `meter-reading.meter.read`

## query meterChanges

```graphql
meterChanges(sinceTs: Long! from: String limit: Int): QueryResultOfMeter!
```

必要な権限: 要認証、スコープ `meter-reading.meter.read`

## query facilityChanges

```graphql
facilityChanges(sinceTs: Long! from: String limit: Int): QueryResultOfFacility!
```

必要な権限: 要認証、スコープ `meter-reading.facility.read`

## query meterQuotaUsage

```graphql
meterQuotaUsage(meterMonth: String!): MeterQuotaUsage!
```

必要な権限: 要認証、スコープ `meter-reading.meter.read`

## query isMonthInitialized

```graphql
isMonthInitialized(facilityId: String! yearMonth: String!): Boolean!
```

必要な権限: 要認証、スコープ `meter-reading.meter.read`

## mutation createRole

```graphql
createRole(input: CreateRoleInput!): RolePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.role.write`

## mutation updateRole

```graphql
updateRole(input: UpdateRoleInput!): RolePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.role.write`

## mutation deleteRole

```graphql
deleteRole(roleId: String!): DeleteRolePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.role.write`

## mutation assignRoleToMember

```graphql
assignRoleToMember(input: AssignRoleToMemberInput!): AssignRolePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.role.assign`

## mutation removeRoleFromMember

```graphql
removeRoleFromMember(input: RemoveRoleFromMemberInput!): RemoveRolePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.role.assign`

## mutation createFeatureFlag

```graphql
createFeatureFlag(input: CreateFeatureFlagInput!): FeatureFlagPayload!
```

必要な権限: System 組織の管理者のみ

## mutation updateFeatureFlag

```graphql
updateFeatureFlag(input: UpdateFeatureFlagInput!): FeatureFlagPayload!
```

必要な権限: System 組織の管理者のみ

## mutation deleteFeatureFlag

```graphql
deleteFeatureFlag(featureFlagId: String!): DeleteFeatureFlagPayload!
```

必要な権限: System 組織の管理者のみ

## mutation createApiKey

```graphql
createApiKey(input: CreateApiKeyInput!): CreateApiKeyPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.api-key.write`、DeniesOAuthConnection、DeniesApiKey

## mutation revokeApiKey

```graphql
revokeApiKey(input: RevokeApiKeyInput!): RevokeApiKeyPayload!
```

API キーを失効する。自分のキー (platform.api-key.write) か、同じ組織のメンバーのキー (platform.member.write)。権限のないキーは NOT_FOUND。。必要な権限: 組織に所属していること

## mutation removeSession

```graphql
removeSession: RemoveSessionPayload!
```

## mutation createMagicLink

```graphql
createMagicLink(input: CreateMagicLinkInput!): CreateMagicLinkPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.magic-link.write`、DeniesOAuthConnection

## mutation deleteMagicLink

```graphql
deleteMagicLink(input: DeleteMagicLinkInput!): DeleteMagicLinkPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.magic-link.write`

## mutation requestNewPasskey

```graphql
requestNewPasskey: NewPasskeyRequest!
```

必要な権限: 組織に所属していること、DeniesOAuthConnection、DeniesApiKey

## mutation deleteIdentifier

```graphql
deleteIdentifier(identifierId: String!): DeleteIdentifierPayload!
```

必要な権限: 組織に所属していること

## mutation createCheckoutSession

```graphql
createCheckoutSession(input: CheckoutSessionInput!): CreateCheckoutSessionPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.billing.manage`

## mutation createCustomerPortalSession

```graphql
createCustomerPortalSession(input: CustomerPortalSessionInput!): CreateCustomerPortalSessionPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.billing.manage`

## mutation startOrganizationImpersonation

```graphql
startOrganizationImpersonation(input: StartOrganizationImpersonationInput!): StartImpersonationPayload!
```

必要な権限: System 組織の管理者のみ

## mutation endOrganizationImpersonation

```graphql
endOrganizationImpersonation: EndImpersonationPayload!
```

必要な権限: 要認証

## mutation grantLifetimeLicense

```graphql
grantLifetimeLicense(input: GrantLifetimeLicenseRequestInput!): LicenseGrant!
```

必要な権限: System 組織の管理者のみ

## mutation revokeLifetimeLicense

```graphql
revokeLifetimeLicense(input: RevokeLifetimeLicenseRequestInput!): Boolean!
```

必要な権限: System 組織の管理者のみ

## mutation issueLineLinkCode

```graphql
issueLineLinkCode(input: IssueLineLinkCodeInput!): IssueLineLinkCodePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.line-link.write`

## mutation unlinkLineAccount

```graphql
unlinkLineAccount(input: UnlinkLineAccountInput!): UnlinkLineAccountPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.line-link.write`

## mutation linkLineAccountFromMessage

```graphql
linkLineAccountFromMessage(input: LinkLineAccountFromMessageInput!): LinkLineAccountFromMessagePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.line-link.write`

## mutation sendLineMessage

```graphql
sendLineMessage(to: String! text: String retryKey: UUID attachments: [String!]): SendLineMessagePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.send`

## mutation sendLineBroadcast

```graphql
sendLineBroadcast(memberIds: [String!]! text: String retryKey: UUID attachments: [String!]): SendLineBroadcastPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.send`

## mutation createMember

```graphql
createMember(input: CreateMemberInput!): MemberPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.write`

## mutation updateMember

```graphql
updateMember(input: UpdateMemberInput!): MemberPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.write`

## mutation updateMemberStatus

```graphql
updateMemberStatus(input: UpdateMemberStatusInput!): UpdateMemberStatusPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.write`

## mutation deleteMember

```graphql
deleteMember(input: DeleteMemberInput!): DeleteMemberPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.member.write`

## mutation revokeMemberSessions

```graphql
revokeMemberSessions(input: RevokeMemberSessionsInput!): RevokeMemberSessionsPayload!
```

メンバーをすべての端末からログアウトさせる (5 分以内)。本人か platform.member.write を持つ人が使える。ログインの方法の登録と API キーは残る。。必要な権限: 組織に所属していること

## mutation approveOAuthAuthorization

```graphql
approveOAuthAuthorization(input: OAuthAuthorizationRequestInput!): OAuthAuthorizationResult!
```

必要な権限: 組織に所属していること

## mutation registerOAuthClient

```graphql
registerOAuthClient(input: RegisterOAuthClientInput!): RegisterOAuthClientPayload!
```

必要な権限: System 組織の管理者のみ、DeniesOAuthConnection

## mutation revokeOAuthClient

```graphql
revokeOAuthClient(input: RevokeOAuthClientInput!): OAuthClient
```

必要な権限: System 組織の管理者のみ

## mutation revokeOAuthGrant

```graphql
revokeOAuthGrant(input: RevokeOAuthGrantInput!): OAuthGrant
```

必要な権限: 組織に所属していること

## mutation createCustomerOrganization

```graphql
createCustomerOrganization(input: CreateCustomerOrganizationInput!): CreateCustomerOrganizationPayload!
```

必要な権限: System 組織の管理者のみ

## mutation updateOrganizationLineSettings

```graphql
updateOrganizationLineSettings(input: UpdateOrganizationLineSettingsInput!): UpdateOrganizationPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.organization.write`

## mutation updateOrganizationLineSecrets

```graphql
updateOrganizationLineSecrets(input: UpdateOrganizationLineSecretsInput!): UpdateOrganizationPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.organization.write`

## mutation setUpLineStaffRichMenu

```graphql
setUpLineStaffRichMenu: SetUpLineStaffRichMenuPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.organization.write`

## mutation updateLineStaffRichMenuRoles

```graphql
updateLineStaffRichMenuRoles(input: UpdateLineStaffRichMenuRolesInput!): UpdateLineStaffRichMenuRolesPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.organization.write`

## mutation applyLineStaffRichMenu

```graphql
applyLineStaffRichMenu: ApplyLineStaffRichMenuPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.organization.write`

## mutation resolvePersonConversation

```graphql
resolvePersonConversation(input: ResolvePersonConversationInput!): ResolvePersonConversationPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.line-message.read`

## mutation registerPushSubscription

```graphql
registerPushSubscription(input: RegisterPushSubscriptionInput!): RegisterPushSubscriptionPayload!
```

必要な権限: 組織に所属していること

## mutation confirmPushSubscription

```graphql
confirmPushSubscription(input: ConfirmPushSubscriptionInput!): ConfirmPushSubscriptionPayload!
```

必要な権限: 組織に所属していること

## mutation removePushSubscription

```graphql
removePushSubscription(id: String!): RemovePushSubscriptionPayload!
```

必要な権限: 組織に所属していること

## mutation sendTestPushNotification

```graphql
sendTestPushNotification(id: String!): SendTestPushNotificationPayload!
```

必要な権限: 組織に所属していること

## mutation uploadSharedFile

```graphql
uploadSharedFile(input: UploadSharedFileInput!): UploadSharedFilePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.shared-file.write`

## mutation createFileShareLink

```graphql
createFileShareLink(input: CreateFileShareLinkInput!): CreateFileShareLinkPayload!
```

必要な権限: 組織に所属していること、スコープ `platform.shared-file.write`

## mutation revokeFileShareLink

```graphql
revokeFileShareLink(token: String!): SharedFileChangePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.shared-file.write`

## mutation deleteSharedFile

```graphql
deleteSharedFile(id: String!): SharedFileChangePayload!
```

必要な権限: 組織に所属していること、スコープ `platform.shared-file.write`

## mutation createContract

```graphql
createContract(input: CreateContractInput!): ContractPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation updateContract

```graphql
updateContract(input: UpdateContractInput!): ContractPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation updateContractStatus

```graphql
updateContractStatus(input: UpdateContractStatusInput!): ContractPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation scheduleSpotContract

```graphql
scheduleSpotContract(input: ScheduleSpotContractInput!): ContractPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation reviseContract

```graphql
reviseContract(input: ReviseContractInput!): ReviseContractPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation shareContract

```graphql
shareContract(input: ShareContractInput!): ContractPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation endContractShare

```graphql
endContractShare(input: EndContractShareInput!): ContractPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation createBillingMonth

```graphql
createBillingMonth(input: CreateBillingMonthInput!): CreateBillingMonthPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation setBillingAdjustment

```graphql
setBillingAdjustment(input: SetBillingAdjustmentInput!): BillingAdjustmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation deleteBillingAdjustment

```graphql
deleteBillingAdjustment(input: DeleteBillingAdjustmentInput!): BillingAdjustmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation issueInvoice

```graphql
issueInvoice(input: IssueInvoiceInput!): InvoicePayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation recordReceivedInvoice

```graphql
recordReceivedInvoice(input: RecordReceivedInvoiceInput!): InvoicePayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation reissueInvoice

```graphql
reissueInvoice(input: ReissueInvoiceInput!): InvoicePayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation cancelInvoice

```graphql
cancelInvoice(input: CancelInvoiceInput!): InvoicePayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation inviteOrganizationLink

```graphql
inviteOrganizationLink(input: InviteOrganizationLinkInput!): OrganizationLinkPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.partner-link.write`

## mutation acceptOrganizationLink

```graphql
acceptOrganizationLink(input: AcceptOrganizationLinkInput!): AcceptOrganizationLinkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.partner-link.write`

## mutation revokeOrganizationLink

```graphql
revokeOrganizationLink(input: RevokeOrganizationLinkInput!): OrganizationLinkPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.partner-link.write`

## mutation createPartner

```graphql
createPartner(input: CreatePartnerInput!): PartnerPayload!
```

必要な権限: 組織に所属していること、スコープ `works.partner.write`

## mutation updatePartner

```graphql
updatePartner(input: UpdatePartnerInput!): PartnerPayload!
```

必要な権限: 組織に所属していること、スコープ `works.partner.write`

## mutation updatePartnerStatus

```graphql
updatePartnerStatus(input: UpdatePartnerStatusInput!): UpdatePartnerStatusPayload!
```

必要な権限: 組織に所属していること、スコープ `works.partner.write`

## mutation deletePartner

```graphql
deletePartner(input: DeletePartnerInput!): DeletePartnerPayload!
```

必要な権限: 組織に所属していること、スコープ `works.partner.write`

## mutation createSavedWorkFilter

```graphql
createSavedWorkFilter(input: CreateSavedWorkFilterInput!): SavedWorkFilterPayload!
```

必要な権限: 組織に所属していること、スコープ `works.saved-filter.write`

## mutation updateSavedWorkFilter

```graphql
updateSavedWorkFilter(input: UpdateSavedWorkFilterInput!): SavedWorkFilterPayload!
```

必要な権限: 組織に所属していること、スコープ `works.saved-filter.write`

## mutation deleteSavedWorkFilter

```graphql
deleteSavedWorkFilter(id: String!): SavedWorkFilterPayload!
```

必要な権限: 組織に所属していること、スコープ `works.saved-filter.write`

## mutation setExecutionTagValues

```graphql
setExecutionTagValues(input: SetExecutionTagValuesInput!): TagValuesPayload!
```

必要な権限: 組織に所属していること、スコープ `works.schedule.adjust`

## mutation setBillingTagValues

```graphql
setBillingTagValues(input: SetBillingTagValuesInput!): TagValuesPayload!
```

必要な権限: 組織に所属していること、スコープ `works.contract.write`

## mutation recordWorkActivity

```graphql
recordWorkActivity(input: RecordWorkActivityInput!): RecordWorkActivityPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`

## mutation correctWorkActivity

```graphql
correctWorkActivity(input: CorrectWorkActivityInput!): CorrectWorkActivityPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`、スコープ `works.activity.write`

## mutation retractWorkActivity

```graphql
retractWorkActivity(input: RetractWorkActivityInput!): RetractWorkActivityPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`、スコープ `works.activity.write`

## mutation uploadWorkFile

```graphql
uploadWorkFile(input: UploadWorkFileInput!): WorkFilePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation updateWorkFile

```graphql
updateWorkFile(input: UpdateWorkFileInput!): WorkFilePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation relateWorkFile

```graphql
relateWorkFile(input: RelateWorkFileInput!): WorkFilePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation setWorkFileSharing

```graphql
setWorkFileSharing(input: SetWorkFileSharingInput!): WorkFilePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation setWorkFileReportsToClient

```graphql
setWorkFileReportsToClient(input: SetWorkFileReportsToClientInput!): WorkFilePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation unrelateWorkFile

```graphql
unrelateWorkFile(input: UnrelateWorkFileInput!): WorkFilePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation resolveWorkFiles

```graphql
resolveWorkFiles(input: ResolveWorkFilesInput!): ResolveWorkFilesPayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.read`

## mutation deleteWorkFile

```graphql
deleteWorkFile(id: String!): WorkFilePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation createWorkFileShareLink

```graphql
createWorkFileShareLink(input: CreateWorkFileShareLinkInput!): CreateFileShareLinkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation revokeWorkFileShareLink

```graphql
revokeWorkFileShareLink(token: String!): SharedFileChangePayload!
```

必要な権限: 組織に所属していること、スコープ `works.file.write`

## mutation sendWorkMessage

```graphql
sendWorkMessage(input: SendWorkMessageInput!): WorkMessagePayload!
```

必要な権限: 組織に所属していること、スコープ `works.message.write`

## mutation editWorkMessage

```graphql
editWorkMessage(input: EditWorkMessageInput!): WorkMessagePayload!
```

必要な権限: 組織に所属していること、スコープ `works.message.write`

## mutation retractWorkMessage

```graphql
retractWorkMessage(input: RetractWorkMessageInput!): WorkMessagePayload!
```

必要な権限: 組織に所属していること、スコープ `works.message.write`

## mutation acknowledgeWorkMessage

```graphql
acknowledgeWorkMessage(input: AcknowledgeWorkMessageInput!): WorkMessagePayload!
```

必要な権限: 組織に所属していること、スコープ `works.message.write`

## mutation markWorkConversationRead

```graphql
markWorkConversationRead(input: MarkWorkConversationReadInput!): MarkWorkConversationReadPayload!
```

必要な権限: 組織に所属していること、スコープ `works.message.read`

## mutation resolveWorkConversation

```graphql
resolveWorkConversation(input: ResolveWorkConversationInput!): ResolveWorkConversationPayload!
```

必要な権限: 組織に所属していること、スコープ `works.message.read`

## mutation createWork

```graphql
createWork(input: CreateWorkInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation updateWork

```graphql
updateWork(input: UpdateWorkInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation scheduleSpotWork

```graphql
scheduleSpotWork(input: ScheduleSpotWorkInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation reflectWorkToPastMonths

```graphql
reflectWorkToPastMonths(input: ReflectWorkToPastMonthsInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation updateWorkStatus

```graphql
updateWorkStatus(input: UpdateWorkStatusInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation deleteWork

```graphql
deleteWork(input: DeleteWorkInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation createAssignmentFrame

```graphql
createAssignmentFrame(input: CreateAssignmentFrameInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation updateAssignmentFrame

```graphql
updateAssignmentFrame(input: UpdateAssignmentFrameInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation deleteAssignmentFrame

```graphql
deleteAssignmentFrame(input: DeleteAssignmentFrameInput!): WorkPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation createAssignment

```graphql
createAssignment(input: CreateAssignmentInput!): AssignmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.assignment.write`

## mutation updateAssignment

```graphql
updateAssignment(input: UpdateAssignmentInput!): AssignmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.assignment.write`

## mutation deleteAssignment

```graphql
deleteAssignment(input: DeleteAssignmentInput!): AssignmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.assignment.write`

## mutation createScheduleAdjustment

```graphql
createScheduleAdjustment(input: CreateAdjustmentInput!): CreateAdjustmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.schedule.adjust`

## mutation updateScheduleAdjustment

```graphql
updateScheduleAdjustment(input: UpdateAdjustmentInput!): UpdateAdjustmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.schedule.adjust`

## mutation deleteScheduleAdjustment

```graphql
deleteScheduleAdjustment(input: DeleteAdjustmentInput!): DeleteAdjustmentPayload!
```

必要な権限: 組織に所属していること、スコープ `works.schedule.adjust`

## mutation registerAbsence

```graphql
registerAbsence(input: RegisterAbsenceInput!): RegisterAbsencePayload!
```

必要な権限: 組織に所属していること、スコープ `works.absence.write`

## mutation updateAbsence

```graphql
updateAbsence(input: UpdateAbsenceInput!): UpdateAbsencePayload!
```

必要な権限: 組織に所属していること、スコープ `works.absence.write`

## mutation cancelAbsence

```graphql
cancelAbsence(input: CancelAbsenceInput!): CancelAbsencePayload!
```

必要な権限: 組織に所属していること、スコープ `works.absence.write`

## mutation createExecutionMonth

```graphql
createExecutionMonth(input: CreateExecutionMonthInput!): CreateExecutionMonthPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation deleteExecutionMonth

```graphql
deleteExecutionMonth(input: DeleteExecutionMonthInput!): DeleteExecutionMonthPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation registerNationalHolidays

```graphql
registerNationalHolidays(input: RegisterNationalHolidaysInput!): RegisterNationalHolidaysPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation unregisterNationalHolidays

```graphql
unregisterNationalHolidays(input: UnregisterNationalHolidaysInput!): UnregisterNationalHolidaysPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work.write`

## mutation adjustReceivedSchedule

```graphql
adjustReceivedSchedule(input: AdjustReceivedScheduleInput!): AdjustReceivedSchedulePayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.schedule.adjust`

## mutation submitWorkMonth

```graphql
submitWorkMonth(input: SubmitWorkMonthInput!): SubmitWorkMonthPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.write`

## mutation submitWorkReports

```graphql
submitWorkReports(input: SubmitWorkReportsInput!): SubmitWorkReportsPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.write`、スコープ `works.file.write`

## mutation setWorkClientSubmission

```graphql
setWorkClientSubmission(input: SetWorkClientSubmissionInput!): WorkPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.write`

## mutation withdrawWorkSubmission

```graphql
withdrawWorkSubmission(input: WithdrawWorkSubmissionInput!): WithdrawWorkSubmissionPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.write`

## mutation markWorkSubmissionsRead

```graphql
markWorkSubmissionsRead(input: MarkWorkSubmissionsReadInput!): MarkWorkSubmissionsReadPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.read`

## mutation shareWorkDefinition

```graphql
shareWorkDefinition(input: ShareWorkDefinitionInput!): ShareWorkDefinitionPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.submission.write`

## mutation resharePartnerWorkDefinitions

```graphql
resharePartnerWorkDefinitions(input: ResharePartnerWorkDefinitionsInput!): ResharePartnerWorkDefinitionsPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.work.write`

## mutation detachWork

```graphql
detachWork(input: DetachWorkInput!): WorkPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.work.write`

## mutation setWorkClientPartner

```graphql
setWorkClientPartner(input: SetWorkClientPartnerInput!): WorkPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.work.write`

## mutation setWorkContractorPartner

```graphql
setWorkContractorPartner(input: SetWorkContractorPartnerInput!): WorkPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.sharing`、スコープ `works.work.write`

## mutation createWorkTagKey

```graphql
createWorkTagKey(input: CreateWorkTagKeyInput!): WorkTagKeyPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work-tag-key.write`

## mutation updateWorkTagKey

```graphql
updateWorkTagKey(input: UpdateWorkTagKeyInput!): WorkTagKeyPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work-tag-key.write`

## mutation retireWorkTagKey

```graphql
retireWorkTagKey(input: RetireWorkTagKeyInput!): WorkTagKeyPayload!
```

必要な権限: 組織に所属していること、スコープ `works.work-tag-key.write`

## mutation rebuildWorkVisits

```graphql
rebuildWorkVisits(from: LocalDate! to: LocalDate! workerId: String): RebuildWorkVisitsPayload!
```

必要な権限: 組織に所属していること、機能フラグ `works.activity`、スコープ `works.activity.write`

## mutation uploadFacilityReportTemplate

```graphql
uploadFacilityReportTemplate(input: UploadFacilityReportTemplateInput!): FacilityReportTemplatePayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.report.template.write`、機能フラグ `meter-reading.report.custom-template`

## mutation deleteFacilityReportTemplate

```graphql
deleteFacilityReportTemplate(facilityId: String!): DeleteFacilityReportTemplatePayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.report.template.write`、機能フラグ `meter-reading.report.custom-template`

## mutation createFacility

```graphql
createFacility(input: CreateFacilityInput!): FacilityPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.facility.write`

## mutation updateFacility

```graphql
updateFacility(input: UpdateFacilityInput!): FacilityPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.facility.write`

## mutation archiveFacility

```graphql
archiveFacility(input: ArchiveFacilityInput!): FacilityPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.facility.write`

## mutation unarchiveFacility

```graphql
unarchiveFacility(input: UnarchiveFacilityInput!): FacilityPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.facility.write`

## mutation createMeter

```graphql
createMeter(input: CreateMeterInput!): MeterPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.meter.write`

## mutation updateMeter

```graphql
updateMeter(input: UpdateMeterInput!): MeterPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.meter.write`

## mutation archiveMeter

```graphql
archiveMeter(input: ArchiveMeterInput!): MeterPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.meter.write`

## mutation recordMeterValue

```graphql
recordMeterValue(input: RecordMeterValueInput!): MeterPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.reading.write`

## mutation clearMeterValue

```graphql
clearMeterValue(input: ClearMeterValueInput!): MeterPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.reading.write`

## mutation initializeMonth

```graphql
initializeMonth(input: InitializeMonthInput!): InitializeMonthPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.reading.write`

## mutation createShareLink

```graphql
createShareLink(input: CreateShareLinkInput!): MeterReportSharePayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.report.share`

## mutation uploadMeterPhoto

```graphql
uploadMeterPhoto(input: UploadMeterPhotoInput!): MeterPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.reading.write`

## mutation uploadPhoto

```graphql
uploadPhoto(input: UploadPhotoInput!): PhotoPayload!
```

必要な権限: 組織に所属していること、スコープ `meter-reading.reading.write`

## interface Identifier

```graphql
type: IdentifierType!
value: String!
id: String!
name: String!
createdAt: DateTime!
lastUsedAt: DateTime!
partitionKey: String!
member: MemberReference!
```

## type Absence

```graphql
partitionKey: String!
delete: Absence!
id: String!
memberId: String!
organizationId: String!
date: LocalDate!
timeFrame: TimeFrame!
deleted: Boolean!
hasErrors: Boolean!
errors: [ValidationError!]!
member: Member
```

## type AcceptOrganizationLinkPayload

```graphql
result: AcceptOrganizationLinkResult!
link: OrganizationLink
partner: Partner
```

## type ActivityActorRef

```graphql
type: ActivityActorType!
id: String!
organizationId: String
impersonationSessionId: String
```

## type ActivityCorrected

```graphql
type: WorkActivityEventType!
targetId: String!
patch: ActivityPatch!
reason: String!
id: String!
workId: String!
recordedAt: DateTime!
recorder: ActivityActorRef!
source: ActivitySource!
```

## type ActivityCorrectionEntry

```graphql
correction: ActivityCorrected!
applied: Boolean!
```

## type ActivityPatch

```graphql
occurredAt: DateTime
executionScheduleId: String
kind: ActivityKind
visibility: ActivityVisibility
```

## type ActivityPerformer

```graphql
worker: WorkerRef!
displayName: String
```

## type ActivityRecorded

```graphql
type: WorkActivityEventType!
executionScheduleId: String
kind: ActivityKind!
occurredAt: DateTime!
performer: ActivityPerformer!
location: GeoPoint
geofenceSnapshot: GeofenceSnapshot
visibility: ActivityVisibility!
id: String!
workId: String!
recordedAt: DateTime!
recorder: ActivityActorRef!
source: ActivitySource!
```

## type ActivityRetracted

```graphql
type: WorkActivityEventType!
targetId: String!
reason: String!
id: String!
workId: String!
recordedAt: DateTime!
recorder: ActivityActorRef!
source: ActivitySource!
```

## type ActivityWarning

```graphql
kind: ActivityWarningKind!
severity: ActivityWarningSeverity!
```

## type AdjustReceivedSchedulePayload

```graphql
adjustment: ExecutionScheduleAdjustment!
```

## type ApiKey

```graphql
partitionKey: String!
id: String!
member: MemberReference!
name: String!
createdAt: DateTime!
revokedAt: DateTime
isRevoked: Boolean!
```

## type ApplyLineStaffRichMenuPayload

```graphql
result: ApplyLineStaffRichMenuResult!
shownCount: Int!
hiddenCount: Int!
```

## type AssignRolePayload

```graphql
memberRole: MemberRole!
```

## type Assignment

```graphql
id: String!
workId: String!
assignmentFrameId: String!
scheduleConstraint: ScheduleConstraint!
hasErrors: Boolean!
errors: [ValidationError!]!
creatorMemberId: String!
worker: IWorker!
work: Work!
assignmentFrame: AssignmentFrame!
```

## type AssignmentFrame

```graphql
id: String!
name: String!
minimumRequiredPersonMinutesByExecution: Int!
minimumRequiredWorkersByExecution: Int!
scheduledPersonMinutes: Int!
effectiveFrom: LocalDate
effectiveUntil: LocalDate
assignments(year: Int! month: Int!): QueryResultOfAssignment!
```

## type AssignmentPayload

```graphql
assignment: Assignment!
endedAssignment: Assignment
```

## type Billing

```graphql
id: String!
yearMonth: YearMonth!
contract: Contract!
contractId: String!
contractName: String!
partnerId: String!
direction: ContractDirection!
invoiceSeparately: Boolean!
periodFrom: LocalDate!
periodTo: LocalDate!
closingDate: LocalDate!
dueDate: LocalDate!
lines: [BillingLine!]!
taxTotals: [BillingTaxTotal!]!
executions: [BillingExecution!]!
taxRounding: TaxRounding!
adjustment: BillingAdjustmentChanges
skipped: Boolean!
invoice: BillingInvoiceRef
net: Long!
tax: Long!
total: Long!
tags: [WorkTag!]!
tagAssignment: TagAssignment
```

## type BillingAccount

```graphql
id: String!
organizationId: String!
stripeCustomerId: String!
```

## type BillingAdjustment

```graphql
id: String!
contractId: String!
yearMonth: YearMonth!
skipped: Boolean!
itemOverrides: [BillingItemOverride!]!
addedItems: [ContractItem!]!
removedItemIds: [String!]!
updatedAt: DateTime
```

## type BillingAdjustmentChanges

```graphql
skipped: Boolean!
itemOverrides: [BillingItemOverride!]!
addedItems: [ContractItem!]!
removedItemIds: [String!]!
```

## type BillingAdjustmentPayload

```graphql
adjustment: BillingAdjustment
billing: Billing
```

## type BillingExecution

```graphql
workId: String!
executionScheduleId: String!
date: LocalDate
```

## type BillingGroup

```graphql
partnerId: String!
direction: ContractDirection!
yearMonth: YearMonth!
closingDate: LocalDate!
dueDate: LocalDate!
billings: [Billing!]!
taxTotals: [BillingTaxTotal!]!
invoice: BillingInvoiceRef
net: Long!
tax: Long!
total: Long!
partner: Partner
invoiceRecord: Invoice
```

## type BillingInvoiceRef

```graphql
invoiceId: String!
number: String!
version: Int!
state: InvoiceState!
```

## type BillingItemOverride

```graphql
itemId: String!
quantity: Decimal
unitAmount: Long
note: String
```

## type BillingLine

```graphql
itemId: String!
name: String!
quantity: Decimal!
unit: String!
unitAmount: Long!
amount: Long!
taxCategory: TaxCategory!
workIds: [String!]!
note: String
```

## type BillingMonth

```graphql
id: String!
yearMonth: YearMonth!
status: BillingMonthStatus!
```

## type BillingTaxTotal

```graphql
taxCategory: TaxCategory!
net: Long!
tax: Long!
ratePercent: Int!
```

## type BillingTerms

```graphql
trialPeriodDays: Int
setupFee: SetupFeeTerms
```

## type ByYearsConstraint

```graphql
interval: Int!
startYear: Int!
```

## type CancelAbsencePayload

```graphql
id: String!
```

## type ConfirmPushSubscriptionPayload

```graphql
result: ConfirmPushSubscriptionResult!
subscription: PushSubscription
```

## type Contract

```graphql
id: String!
name: String!
partnerId: String!
direction: ContractDirection!
status: GenericEntityStatus!
frequency: ScheduleFrequency!
scheduleConstraint: ScheduleConstraint!
spot: SpotSchedule
paymentTerms: PaymentTerms!
invoiceSeparately: Boolean!
items: [ContractItem!]!
billingTagKeyIds: [String!]!
share: ContractShare
origin: ContractOrigin
internalNote: String
partner: Partner
billings: [Billing!]!
tags: [WorkTag!]!
```

## type ContractItem

```graphql
id: String!
name: String!
quantity: Decimal!
unit: String!
unitAmount: Long!
taxCategory: TaxCategory!
fromMonth: YearMonth
toMonth: YearMonth
workIds: [String!]!
```

## type ContractOrigin

```graphql
organizationId: String!
contractId: String!
receivedAt: DateTime!
version: Int!
endedAt: DateTime
```

## type ContractPayload

```graphql
contract: Contract!
```

## type ContractShare

```graphql
targetOrganizationId: String!
targetContractId: String!
version: Int!
sharedAt: DateTime!
endedAt: DateTime
```

## type CorrectWorkActivityPayload

```graphql
event: ActivityCorrected!
alreadyRecorded: Boolean!
```

## type CreateAdjustmentPayload

```graphql
adjustment: ExecutionScheduleAdjustment!
```

## type CreateApiKeyPayload

```graphql
apiKey: ApiKey!
rawKey: String!
```

## type CreateBillingMonthPayload

```graphql
billingMonth: BillingMonth!
```

## type CreateCheckoutSessionPayload

```graphql
sessionUrl: String!
```

## type CreateCustomerOrganizationPayload

```graphql
result: CreateCustomerOrganizationResult!
organization: Organization
```

## type CreateCustomerPortalSessionPayload

```graphql
sessionUrl: String!
```

## type CreateExecutionMonthPayload

```graphql
month: ExecutionMonth!
```

## type CreateFileShareLinkPayload

```graphql
result: CreateFileShareLinkResult!
link: FileShareLink
```

## type CreateMagicLinkPayload

```graphql
url: String!
```

## type CreateOrganizationPayload

```graphql
result: CreateOrganizationResult!
organization: Organization
```

## type DayOfWeekSpec

```graphql
dayOfWeek: DayOfWeek!
occurrence: Int
```

## type DeleteAdjustmentPayload

```graphql
id: String!
```

## type DeleteExecutionMonthPayload

```graphql
yearMonth: YearMonth!
```

## type DeleteFacilityReportTemplatePayload

```graphql
success: Boolean!
```

## type DeleteFeatureFlagPayload

```graphql
featureFlagId: String!
```

## type DeleteIdentifierPayload

```graphql
success: Boolean!
```

## type DeleteMagicLinkPayload

```graphql
magicLink: MagicLink!
```

## type DeleteMemberPayload

```graphql
member: Member!
```

## type DeletePartnerPayload

```graphql
partner: Partner!
```

## type DeleteRolePayload

```graphql
roleId: String!
```

## type EmailIdentifier

```graphql
email: String!
partitionKey: String!
type: IdentifierType!
value: String!
name: String!
member: MemberReference!
createdAt: DateTime!
lastUsedAt: DateTime!
id: String!
```

## type EndImpersonationPayload

```graphql
result: EndImpersonationResult!
impersonationSession: ImpersonationSession
restoredSession: Session
```

## type ExcludedPeriod

```graphql
name: String
startDate: LocalDate!
endDate: LocalDate!
```

## type ExecutionAbsence

```graphql
absenceId: String!
date: LocalDate!
timeFrame: TimeFrame!
worker: IWorker!
```

## type ExecutionAssignment

```graphql
id: String!
assignmentId: String!
timeFrames: [TimeFrame!]!
effectivePersonMinutes: Int!
worker: IWorker!
```

## type ExecutionAssignmentFrame

```graphql
id: String!
allowFloatingTimeFrame: Boolean!
assignmentFrameId: String!
name: String!
minimumRequiredPersonMinutesByExecution: Int!
minimumRequiredWorkersByExecution: Int!
assignments: [ExecutionAssignment!]!
absentAssignments: [ExecutionAbsence!]!
assignedPersonMinutes: Int!
isFixed: Boolean!
isFulfilled: Boolean!
isRequiredPersonMinutesFullFilled: Boolean!
requiredTimeFrames: [TimeFrame!]!
requiredPersonMinutes: Int!
allowFloatingAssignments: Boolean!
timeFrames: [ExecutionTimeFrame!]!
isRequiredWorkersFullFilled: Boolean!
todos: [TodoItem!]!
```

## type ExecutionMonth

```graphql
id: String!
yearMonth: YearMonth!
status: ExecutionMonthStatus!
monthlyWorkStatuses(showWithoutTodo: Boolean workIds: [String!] from: String count: Int): QueryResultOfMonthlyWorkStatus!
monthlyWorkStatus(workId: String!): MonthlyWorkStatus!
executionSchedules(workerIds: [String!] workIds: [String!] workName: String isFixed: Boolean isFulfilled: Boolean frequencies: [ScheduleFrequency!] tagValues: [WorkTagValueInput!] derivedTagValues: [WorkTagValueInput!] hasContractor: Boolean limit: Int day: Int after: String): [ExecutionSchedule!]!
executionSchedule(scheduleId: String!): ExecutionSchedule
```

## type ExecutionSchedule

```graphql
id: String!
workId: String!
occurrenceIndex: Int
isFromActiveSubmission: Boolean!
adjustment: ExecutionScheduleAdjustment
title: String!
requiredSchedule: Schedule!
adjustedSchedule: Schedule!
assignmentFrames: [ExecutionAssignmentFrame!]!
allowFloatingTimeFrame: Boolean!
isSpot: Boolean!
origin: ExecutionOrigin!
isProvisional: Boolean!
isOverridden: Boolean!
isFixed: Boolean!
assignmentStatus: AssignmentFulfillmentStatus!
isFulfilled: Boolean!
todos: [TodoItem!]!
hasTodos: Boolean!
work: Work
clientPartner: Partner
contractorPartner: Partner
workTags: [WorkTag!]!
tags: [WorkTag!]!
tagAssignment: TagAssignment
```

## type ExecutionScheduleAdjustment

```graphql
id: String!
createdAt: DateTime!
organizationId: String!
requiredSchedule: Schedule!
adjustedSchedule: Schedule!
kind: ExecutionScheduleAdjustmentKind
occurrenceIndex: Int
```

## type ExecutionTimeFrame

```graphql
timeFrame: TimeFrame!
assignmentIds: [String!]!
assignedWorkers: Int!
assignedPersonMinutes: Int!
```

## type Facility

```graphql
id: String!
name: String!
nameReading: String
status: GenericEntityStatus!
lastReadingMonth: String
updatedAt: DateTime
```

## type FacilityPayload

```graphql
facility: Facility
```

## type FacilityReportTemplate

```graphql
id: String!
facilityId: String!
originalFileName: String!
uploadedAt: DateTime!
status: FacilityReportTemplateStatus!
updatedAt: DateTime
```

## type FacilityReportTemplatePayload

```graphql
template: FacilityReportTemplate!
```

## type FeatureFlag

```graphql
partitionKey: String!
isAllowedFor(organizationId: String! roleIds: [String!]!): Boolean!
id: String!
key: String!
description: String!
isEnabled: Boolean!
enabledOrganizationIds: [String!]!
enabledRoleIds: [String!]!
createdAt: DateTime!
```

## type FeatureFlagPayload

```graphql
featureFlag: FeatureFlag!
```

## type FeatureMetadata

```graphql
key: String!
description: String!
```

## type FileShareLink

```graphql
id: String!
fileId: String!
expiresAt: DateTime!
createdByMemberId: String!
createdAt: DateTime!
purpose: String
recipient: String
revokedAt: DateTime
lastAccessedAt: DateTime
accessCount: Int!
url: String!
isUsable: Boolean!
```

## type GeoPoint

```graphql
latitude: Float!
longitude: Float!
accuracyM: Float
```

## type GeofenceSnapshot

```graphql
tagKeyId: String!
allowedValueId: String!
distanceM: Float!
radiusM: Int!
```

## type IdentifierRequirement

```graphql
type: IdentifierType!
priority: IdentifierRequirementPriority!
```

## type ImpersonationSession

```graphql
id: String!
actorMemberId: String!
actorOrganizationId: String!
targetOrganizationId: String!
startedAt: DateTime!
endedAt: DateTime
endReason: ImpersonationEndReason
```

## type InitializeMonthPayload

```graphql
initializedCount: Int!
```

## type InitiateOtpSignInPayload

```graphql
id: String
expiration: DateTime
status: InitiateOtpSignInStatus!
```

## type InitiatePasskeySignInPayload

```graphql
challengeId: UUID!  # Unique identifier for the passkey sign-in challenge
assertionOptions: String!  # JSON-serialized WebAuthn assertion options for the client
```

## type Invoice

```graphql
id: String!
partnerId: String!
direction: ContractDirection!
version: Int!
state: InvoiceState!
number: String!
sequence: Int!
issuedOn: LocalDate!
receivedOn: LocalDate
closingDate: LocalDate!
dueDate: LocalDate!
billings: [InvoiceBilling!]!
taxTotals: [BillingTaxTotal!]!
statedTaxTotals: [BillingTaxTotal!]
taxRounding: TaxRounding!
net: Long!
tax: Long!
total: Long!
statedNet: Long
statedTax: Long
statedTotal: Long
difference: InvoiceDifference
file: InvoiceFile
recordedAt: DateTime!
history: [InvoiceRevision!]!
origin: InvoiceOrigin
partner: Partner
```

## type InvoiceBilling

```graphql
billingId: String!
contractId: String!
contractName: String!
yearMonth: YearMonth!
periodFrom: LocalDate!
periodTo: LocalDate!
lines: [BillingLine!]!
executionScheduleIds: [String!]!
net: Long!
```

## type InvoiceDifference

```graphql
net: Long!
tax: Long!
taxTotals: [BillingTaxTotal!]!
total: Long!
isZero: Boolean!
```

## type InvoiceFile

```graphql
fileName: String!
contentType: String!
size: Long!
contentUrl: String
```

## type InvoiceOrigin

```graphql
organizationId: String!
invoiceId: String!
receivedAt: DateTime!
version: Int!
```

## type InvoicePayload

```graphql
invoice: Invoice!
```

## type InvoiceRevision

```graphql
version: Int!
state: InvoiceState!
number: String!
issuedOn: LocalDate!
receivedOn: LocalDate
closingDate: LocalDate!
dueDate: LocalDate!
billings: [InvoiceBilling!]!
taxTotals: [BillingTaxTotal!]!
statedTaxTotals: [BillingTaxTotal!]
total: Long!
statedTotal: Long
difference: InvoiceDifference
file: InvoiceFile
recordedAt: DateTime!
```

## type IssueLineLinkCodePayload

```graphql
result: IssueLineLinkCodeResult!
code: String
liffUrl: String
expiresAt: DateTime
```

## type LicenseGrant

```graphql
id: String!
organizationId: String!
productCode: ProductCode!
grantedAt: DateTime!
grantedByMemberId: String!
note: String
```

## type LineBotInfoPayload

```graphql
result: LineBotInfoResult!
displayName: String
basicId: String
```

## type LineBroadcastDelivery

```graphql
memberId: String!
memberName: String
result: SendLineMessageResult!
eventId: String
sent: Boolean!
```

## type LineBroadcastRecipient

```graphql
memberId: String!
name: String!
managementNo: String
lineUserId: String!
```

## type LineEvent

```graphql
id: String!
direction: LineEventDirection!
type: String!
sourceType: String
lineUserId: String
groupId: String
messageId: String
messageType: String
text: String
quotedMessageId: String
postbackData: String
fileName: String
sharedFileId: String
occurredAt: DateTime!
receivedAt: DateTime!
cursor: String!
displayName: String
memberId: String
memberName: String
sentByMemberId: String
isBroadcast: Boolean!
contentUrl: String
```

## type LineEventsPage

```graphql
events: [LineEvent!]!
endCursor: String!
hasMore: Boolean!
```

## type LineIdentifier

```graphql
partitionKey: String!
type: IdentifierType!
value: String!
name: String!
loginChannelId: String!
lineUserId: String!
member: MemberReference!
createdAt: DateTime!
lastUsedAt: DateTime!
id: String!
```

## type LineLinkCandidate

```graphql
lineUserId: String!
displayName: String
lastMessage: String!
lastMessageAt: DateTime!
messageCount: Int!
```

## type LineSettings

```graphql
loginChannelId: String
liffId: String
messagingChannelId: String
staffRichMenuId: String
staffRichMenuRoleIds: [String!]!
hasChannelAccessToken: Boolean!
hasChannelSecret: Boolean!
```

## type LineStaffRichMenuMember

```graphql
memberId: String!
name: String!
managementNo: String
state: LineStaffRichMenuState!
shouldShow: Boolean!
```

## type LineStaffRichMenuPayload

```graphql
result: LineStaffRichMenuResult!
richMenuId: String
imageDataUrl: String
members: [LineStaffRichMenuMember!]!
memberLimitExceeded: Boolean!
```

## type LineTalkSummary

```graphql
to: String!
sourceType: String!
displayName: String
memberId: String
memberName: String
lastEvent: LineEvent!
awaitingReply: Boolean!
```

## type LinkLineAccountFromMessagePayload

```graphql
result: LinkLineAccountFromMessageResult!
```

## type LinkLineAccountPayload

```graphql
result: LinkLineAccountResult!
```

## type MagicLink

```graphql
partitionKey: String!
id: String!
url: String!
member: MemberReference!
accountRequirements: AccountRequirements!
createdAt: DateTime!
expiresInMinutes: Int!
expiresAt: DateTime!
isExpired: Boolean!
```

## type MarkWorkConversationReadPayload

```graphql
success: Boolean!
```

## type MarkWorkSubmissionsReadPayload

```graphql
markedCount: Int!
```

## type Member

```graphql
id: String!
name: String!
managementNo: String
status: GenericEntityStatus!
identifiers: [Identifier!]!
apiKeys(from: String count: Int): QueryResultOfApiKey!  # このメンバーが発行した API キー。管理者が確かめて失効するためのもの (キーの中身は返さない)。自分のキーは myApiKeys。
```

## type MemberPayload

```graphql
member: Member!
```

## type MemberReference

```graphql
organizationId: String!
memberId: String!
id: String!
partitionKey: String!
```

## type MemberRole

```graphql
partitionKey: String!
id: String!
memberId: String!
organizationId: String!
roleId: String!
assignedAt: DateTime!
```

## type Meter

```graphql
id: String!
facilityId: String!
meterMonth: String!
meterName: String!
nameReading: String
meterKey: String
displayOrder: Int
meterNo: String
measureDate: String
measureValue: Float
measureValueDecimalDigits: Int
meterPhotoUrl: String
meterPhotoId: String
previousMeterDate: String
previousMeterValue: Float
previousMeterValueDecimalDigits: Int
previousUsedAmount: Float
usedAmount: Float
medianUsedAmount: Float
status: GenericEntityStatus!
updatedAt: DateTime
```

## type MeterPayload

```graphql
meter: Meter!
```

## type MeterQuotaUsage

```graphql
quantity: Int!
currentCount: Int!
limit: Int!
exceeded: Boolean!
isUnlimited: Boolean!
```

## type MeterReportShare

```graphql
id: String!
facilityId: String!
meterMonth: String!
expiresAt: DateTime!
```

## type MeterReportSharePayload

```graphql
share: MeterReportShare!
```

## type MonthlyWorkStatus

```graphql
id: String!
work: Work!
yearMonth: YearMonth!
name: String!
assignments: [Assignment!]!
submission: MonthlyWorkSubmission
executionSchedules: [ExecutionSchedule!]!
isFixed: Boolean!
assignmentStatus: AssignmentFulfillmentStatus!
isFulfilled: Boolean!
etag: String
todos: [TodoItem!]!
hasTodos: Boolean!
executionSchedule(day: Int): ExecutionSchedule!
```

## type MonthlyWorkSubmission

```graphql
version: Int!
status: WorkSubmissionStatus!
executions: [Schedule!]!
```

## type MyActivity

```graphql
id: String!
kind: ActivityKind!
occurredAt: DateTime!
```

## type MyExecutionLocation

```graphql
name: String!
address: String
latitude: Float!
longitude: Float!
radiusMeters: Int!
```

## type MyExecutionSchedule

```graphql
id: String!
workId: String!
workName: String!
date: LocalDate!
timeFrames: [TimeFrame!]!
isFloatingTimeFrame: Boolean!
location: MyExecutionLocation
myActivities: [MyActivity!]!
startedAt: DateTime  # 最新の訪問の開始。開始のない訪問や訪問が無いときは null。
endedAt: DateTime  # 最新の訪問の終了。開いていれば null。
```

## type NationalHoliday

```graphql
partitionKey: String!
date: LocalDate!
name: String!
id: String!
year: String!
```

## type NewPasskeyRequest

```graphql
id: UUID!  # Unique identifier for the passkey request
credentialCreateOptions: String!  # JSON-serialized WebAuthn credential creation options
```

## type NextInvoiceNumber

```graphql
sequence: Int!
number: String!
```

## type NotificationTemplate

```graphql
usage: NotificationTemplateUsage!
id: UUID!
name: String!
template: String!
```

## type OAuthAuthorizationResult

```graphql
status: OAuthAuthorizationStatus!
message: String
redirectUrl: String
clientName: String
scopes: [String!]!
requiresConsent: Boolean!
cancelUrl: String
```

## type OAuthClient

```graphql
partitionKey: String!
id: String!
name: String!
organizationId: String!
redirectUris: [String!]!
createdAt: DateTime!
revokedAt: DateTime
isRevoked: Boolean!
```

## type OAuthGrant

```graphql
partitionKey: String!
id: String!
clientId: String!
clientName: String!
member: MemberReference!
scopes: [String!]!
createdAt: DateTime!
lastUsedAt: DateTime!
revokedAt: DateTime
isRevoked: Boolean!
```

## type Organization

```graphql
id: String!
name: String!
kind: OrganizationKind!
settings: OrganizationSettings!
referral: OrganizationReferral
members(name: String from: String limit: Int): QueryResultOfMember!
member(id: String!): Member!
partners(name: String from: String limit: Int): QueryResultOfPartner!
works(name: String frequencies: [ScheduleFrequency!] statuses: [GenericEntityStatus!]): QueryResultOfWork!
work(id: String!): Work!
executionMonths: [ExecutionMonth!]!
executionMonth(year: Int! month: Int!): ExecutionMonth
monthlyWorkStatuses(year: Int! month: Int! showWithoutTodo: Boolean from: String count: Int): QueryResultOfMonthlyWorkStatus!
monthlyWorkStatus(id: String!): MonthlyWorkStatus!
assignment(id: String!): Assignment!
assignments(assignmentFrameIds: [String!] workId: String worker: WorkerRefInput from: String limit: Int): QueryResultOfAssignment!
worker(workerId: String! workerType: WorkerType!): IWorker
```

## type OrganizationLink

```graphql
id: String!
inviterOrganizationId: String!
accepterOrganizationId: String
status: OrganizationLinkStatus!
createdAt: DateTime!
expiresAt: DateTime!
establishedAt: DateTime
revokedAt: DateTime
isActive: Boolean!
```

## type OrganizationLinkInvitation

```graphql
token: String!
inviterOrganizationId: String!
inviterOrganizationName: String!
expiresAt: DateTime!
canBeAccepted: Boolean!
```

## type OrganizationLinkPayload

```graphql
link: OrganizationLink!
invitationUrl: String
```

## type OrganizationReferral

```graphql
invitationToken: String!
createdAt: DateTime!
```

## type OrganizationSettings

```graphql
notificationTemplate: [NotificationTemplate!]!
line: LineSettings
```

## type OverdueExecution

```graphql
executionScheduleId: String!
workId: String!
workName: String!
date: LocalDate!
worker: OverdueWorker!
scheduledStart: DateTime
reason: OverdueReason!
unlinkedStartAt: DateTime
unlinkedActivityId: String
unlinkedExecutionScheduleId: String
minutesOverdue: Int
```

## type OverdueWorker

```graphql
id: String!
type: WorkerType!
displayName: String
```

## type Partner

```graphql
id: String!
name: String!
status: GenericEntityStatus!
contactMemberIds: [String!]!
organizationLink: OrganizationLink
workDefinitionSharingSummary: PartnerWorkDefinitionSharingSummary!
```

## type PartnerPayload

```graphql
partner: Partner!
```

## type PartnerWorkDefinitionSharingSummary

```graphql
sharedWorkCount: Int!
pendingWorkCount: Int!
```

## type PasskeyIdentifier

```graphql
partitionKey: String!
type: IdentifierType!
value: String!
name: String!
credentialId: [Byte!]!
publicKey: [Byte!]!
signCount: Int!
credType: String!
aaGuid: UUID!
transports: [AuthenticatorTransport!]
isBackupEligible: Boolean!
isBackedUp: Boolean!
member: MemberReference!
createdAt: DateTime!
lastUsedAt: DateTime!
id: String!
```

## type PastWorkSchedule

```graphql
until: LocalDate!
frequency: ScheduleFrequency!
scheduleConstraint: ScheduleConstraint!
allowFloatingTimeFrame: Boolean!
```

## type PaymentTerms

```graphql
closingDay: Int!
paymentMonthOffset: Int!
paymentDay: Int!
```

## type PersonConversationEntry

```graphql
id: String!
channel: PersonConversationChannel!
to: String
sourceType: String!
member: PersonConversationMember
managementNo: String
displayName: String
lastMessage: PersonConversationMessage!
lastInbound: PersonConversationMessage
isUnresolved: Boolean!
resolution: PersonConversationResolved
```

## type PersonConversationMember

```graphql
memberId: String!
name: String!
```

## type PersonConversationMessage

```graphql
eventId: String!
cursor: String!
direction: LineEventDirection!
preview: String!
at: DateTime!
```

## type PersonConversationResolved

```graphql
member: PersonConversationMember
at: DateTime!
```

## type PhotoPayload

```graphql
url: String!
```

## type ProductEntitlement

```graphql
productCode: ProductCode!
isUnlimited: Boolean!
```

## type PushSubscription

```graphql
partitionKey: String!
id: String!
organizationId: String!
memberId: String!
app: String!
deviceName: String!
createdAt: DateTime!
confirmedAt: DateTime!
```

## type QueryResultOfAbsence

```graphql
results: [Absence!]!
continuationToken: String
```

## type QueryResultOfApiKey

```graphql
results: [ApiKey!]!
continuationToken: String
```

## type QueryResultOfAssignment

```graphql
results: [Assignment!]!
continuationToken: String
```

## type QueryResultOfContract

```graphql
results: [Contract!]!
continuationToken: String
```

## type QueryResultOfFacility

```graphql
results: [Facility!]!
continuationToken: String
```

## type QueryResultOfInvoice

```graphql
results: [Invoice!]!
continuationToken: String
```

## type QueryResultOfMagicLink

```graphql
results: [MagicLink!]!
continuationToken: String
```

## type QueryResultOfMember

```graphql
results: [Member!]!
continuationToken: String
```

## type QueryResultOfMeter

```graphql
results: [Meter!]!
continuationToken: String
```

## type QueryResultOfMonthlyWorkStatus

```graphql
results: [MonthlyWorkStatus!]!
continuationToken: String
```

## type QueryResultOfOrganization

```graphql
results: [Organization!]!
continuationToken: String
```

## type QueryResultOfPartner

```graphql
results: [Partner!]!
continuationToken: String
```

## type QueryResultOfWork

```graphql
results: [Work!]!
continuationToken: String
```

## type QueryResultOfWorkTagKey

```graphql
results: [WorkTagKey!]!
continuationToken: String
```

## type RebuildWorkVisitsPayload

```graphql
groups: Int!
upserted: Int!
deleted: Int!
```

## type RecordWorkActivityPayload

```graphql
event: ActivityRecorded!
alreadyRecorded: Boolean!
```

## type RegisterAbsencePayload

```graphql
absence: Absence!
```

## type RegisterNationalHolidaysPayload

```graphql
nationalHolidays: [NationalHoliday!]!
```

## type RegisterNewPasskeyPayload

```graphql
resultCode: RegisterNewPasskeyValidationResult!  # Result code indicating the outcome of the passkey registration
```

## type RegisterOAuthClientPayload

```graphql
client: OAuthClient
clientSecret: String
error: String
```

## type RegisterPushSubscriptionPayload

```graphql
result: RegisterPushSubscriptionResult!
subscription: PushSubscription
```

## type RemovePushSubscriptionPayload

```graphql
success: Boolean!
```

## type RemoveRolePayload

```graphql
memberRoleId: String!
```

## type RemoveSessionPayload

```graphql
removed: Boolean!
```

## type ResharePartnerWorkDefinitionsPayload

```graphql
sharedCount: Int!
failedCount: Int!
```

## type ResolvePersonConversationPayload

```graphql
result: ResolvePersonConversationResult!
isUnresolved: Boolean!
```

## type ResolveWorkConversationPayload

```graphql
success: Boolean!
```

## type ResolveWorkFilesPayload

```graphql
result: WorkFileResult!
resolvedFileIds: [String!]!
```

## type RetractWorkActivityPayload

```graphql
event: ActivityRetracted!
alreadyRecorded: Boolean!
```

## type ReviseContractPayload

```graphql
previousContract: Contract!
contract: Contract!
```

## type RevokeApiKeyPayload

```graphql
result: RevokeApiKeyResult!
apiKey: ApiKey
```

## type RevokeMemberSessionsPayload

```graphql
member: Member!
```

## type Role

```graphql
partitionKey: String!
matchesScope(scopeKey: String!): Boolean!
id: String!
name: String!
description: String!
scopePatterns: [String!]!
assignableByRoleIds: [String!]!
status: RoleStatus!
isInitial: Boolean!
createdAt: DateTime!
organizationId: String
```

## type RolePayload

```graphql
role: Role!
```

## type SavedWorkFilter

```graphql
id: String!
target: SavedWorkFilterTarget!
name: String!
conditions: WorkFilterConditions!
display: WorkViewDisplay!
createdAt: DateTime!
updatedAt: DateTime!
status: GenericEntityStatus!
```

## type SavedWorkFilterCount

```graphql
savedWorkFilter: SavedWorkFilter!
count: Int!
```

## type SavedWorkFilterPayload

```graphql
savedWorkFilter: SavedWorkFilter!
```

## type Schedule

```graphql
ymd: String!
date: LocalDate
yearMonth: YearMonth!
day: Int
timeFrames: [TimeFrame!]!
year: Int!
month: Int!
```

## type ScheduleConstraint

```graphql
months: [Int!]!
startDate: LocalDate!
endDate: LocalDate!
daysOfWeek: [DayOfWeekSpec!]!
daysOfMonth: [Int!]!
excludesNationalHolidays: Boolean!
timeFrames: [TimeFrame!]!
byYears: ByYearsConstraint!
excludedPeriods: [ExcludedPeriod!]!
```

## type ScopeMetadata

```graphql
key: String!
description: String!
```

## type SendLineBroadcastPayload

```graphql
result: SendLineBroadcastResult!
deliveries: [LineBroadcastDelivery!]!
sentCount: Int!
failedCount: Int!
```

## type SendLineMessagePayload

```graphql
result: SendLineMessageResult!
messageId: String
eventId: String
sentAt: DateTime
```

## type SendTestPushNotificationPayload

```graphql
result: SendTestPushNotificationResult!
```

## type Session

```graphql
id: ID!
authenticationMethod: AuthenticationMethods!
accountRequirements: AccountRequirements!
identifierRequirements: IdentifierRequirement!
identifier: Identifier
identifierRegistration: IdentifierRegistration!
member: Member
createdAt: DateTime!
organization: Organization
```

## type SetUpLineStaffRichMenuPayload

```graphql
result: SetUpLineStaffRichMenuResult!
organization: Organization
```

## type SetupFeeTerms

```graphql
priceId: String!
unitAmount: Int!
currency: String!
taxBehavior: String!
```

## type ShareWorkDefinitionPayload

```graphql
targetWorkId: String!
version: Int!
changed: Boolean!
```

## type SharedFile

```graphql
id: String!
fileName: String!
contentType: String!
size: Long!
uploadedByMemberId: String!
uploadedAt: DateTime!
previewContentType: String
hasPreview: Boolean!
links: [FileShareLink!]!
contentUrl: String
```

## type SharedFileChangePayload

```graphql
success: Boolean!
```

## type SignInWithLinePayload

```graphql
result: SignInWithLineResult!
```

## type SignInWithMagicLinkPayload

```graphql
result: SignInWithMagicLinkResult!
requiresAccountAssociation: Boolean!
```

## type SignInWithOtpPayload

```graphql
result: OtpValidationResult!
nextAttemptEnabledAt: DateTime
```

## type SignInWithPasskeyPayload

```graphql
resultCode: SignInWithPasskeyValidationResult!  # Result code indicating the outcome of the passkey sign-in
```

## type SpotOccurrence

```graphql
id: String!
date: LocalDate!
```

## type SpotSchedule

```graphql
occurrences: [SpotOccurrence!]!
dates: [LocalDate!]!
earliestDate: LocalDate
dueDate: LocalDate
state: SpotState!
```

## type StartImpersonationPayload

```graphql
result: StartImpersonationResult!
impersonationSession: ImpersonationSession
session: Session
```

## type SubmitWorkMonthPayload

```graphql
results: [WorkSubmissionResult!]!
```

## type SubmitWorkReportResult

```graphql
workId: String!
executionScheduleId: String!
fileId: String!
status: WorkSubmissionResultStatus!
reason: String
```

## type SubmitWorkReportsPayload

```graphql
results: [SubmitWorkReportResult!]!
```

## type Subscription

```graphql
id: String!
organizationId: String!
stripeSubscriptionId: String!
productCode: ProductCode!
status: SubscriptionStatus!
quantity: Int!
currentPeriodEnd: DateTime!
cancelAtPeriodEnd: Boolean!
lastPaymentAt: DateTime
lastPaymentStatus: PaymentStatus
failureReason: String
setupFeeInvoiceItemId: String
```

## type TagAssignment

```graphql
id: String!
target: TagTarget!
targetId: String!
workId: String
contractId: String
yearMonth: YearMonth!
values: [TagAssignmentValue!]!
history: [TagValueChange!]!
version: Int!
```

## type TagAssignmentValue

```graphql
tagKeyId: String!
value: String!
setAt: DateTime!
setBy: TagValueSetBy!
source: TagValueSource!
```

## type TagValueChange

```graphql
tagKeyId: String!
from: String!
to: String!
setAt: DateTime!
setBy: TagValueSetBy!
source: TagValueSource!
```

## type TagValueSetBy

```graphql
memberId: String!
apiKeyId: String
performer: ActivityPerformer
workVisitId: String
member: Member
```

## type TagValuesPayload

```graphql
tagAssignment: TagAssignment!
tags: [WorkTag!]!
```

## type TimeFrame

```graphql
from: Time!
to: Time!
totalMinutes: Int!
```

## type TodoItem

```graphql
severity: TodoSeverity!
code: String!
path: String
description: String!
```

## type UnlinkLineAccountPayload

```graphql
result: UnlinkLineAccountResult!
```

## type UnregisterNationalHolidaysPayload

```graphql
date: LocalDate!
```

## type UpdateAbsencePayload

```graphql
absence: Absence!
```

## type UpdateAdjustmentPayload

```graphql
adjustment: ExecutionScheduleAdjustment!
```

## type UpdateLineStaffRichMenuRolesPayload

```graphql
result: UpdateLineStaffRichMenuRolesResult!
organization: Organization
```

## type UpdateMemberStatusPayload

```graphql
result: GenericUpdateStatusResult!
member: Member!
```

## type UpdateOrganizationPayload

```graphql
result: UpdateOrganizationResult!
organization: Organization
```

## type UpdatePartnerStatusPayload

```graphql
result: GenericUpdateStatusResult!
partner: Partner!
```

## type UploadSharedFilePayload

```graphql
result: UploadSharedFileResult!
file: SharedFile
```

## type ValidationError

```graphql
path: String!
code: String!
```

## type WithdrawWorkSubmissionPayload

```graphql
workId: String!
version: Int!
changed: Boolean!
```

## type Work

```graphql
id: String!
name: String!
scheduleConstraint: ScheduleConstraint!
frequency: ScheduleFrequency!
allowFloatingTimeFrame: Boolean!
pastSchedules: [PastWorkSchedule!]!
scheduleEffectiveFrom: LocalDate
spot: SpotSchedule
precautionsForResident: String
assignmentFrames: [AssignmentFrame!]!
clientSubmission: WorkClientSubmission
origin: WorkOrigin
executionTagKeyIds: [String!]!
contactMemberIds: [String!]!
messageMemberIds: [String!]!
omitsMessageBodyInMail: Boolean!
scheduledPersonMinutes: Int!
todos: [TodoItem!]!
hasTodos: Boolean!
status: GenericEntityStatus!
hasBeenDefinitionShared: Boolean!
hasUnsharedDefinitionChanges: Boolean!
hasRevokedDefinitionShare: Boolean!
clientPartner: Partner
contractorPartner: Partner
definitionSharingStatus(partnerId: String!): WorkDefinitionSharingStatus!
tags: [WorkTag!]!
```

## type WorkActivity

```graphql
id: String!
workId: String!
executionScheduleId: String
kind: ActivityKind!
occurredAt: DateTime!
performer: ActivityPerformer!
location: GeoPoint
geofenceSnapshot: GeofenceSnapshot
visibility: ActivityVisibility!
recordedAt: DateTime!
recorder: ActivityActorRef!
source: ActivitySource!
original: ActivityRecorded!
corrections: [ActivityCorrectionEntry!]!
retraction: ActivityRetracted
warnings: [ActivityWarning!]!
retracted: Boolean!
timeSource: ActivityTimeSource!
```

## type WorkClientSubmission

```graphql
plan: WorkPlanSubmissionMode!
file: WorkReportSubmission!
```

## type WorkConversationEntry

```graphql
yearMonth: YearMonth
partnerId: String
executionDate: LocalDate
isUnread: Boolean!
isUnresolved: Boolean!
isUnresolvedByAnyone: Boolean!
canResolve: Boolean!
unresolvedMembers: [WorkMemberName!]!
resolution: WorkResolution
lastMessageId: String!
lastAuthorName: String!
lastBody: String!
lastSentAt: DateTime!
workId: String!
workName: String!
partner: Partner
```

## type WorkConversationTab

```graphql
partnerId: String
canSend: Boolean!
splitsByDate: Boolean!
entries: [WorkConversationEntry!]!
previousYearMonth: YearMonth
partner: Partner
```

## type WorkDefinitionSharingStatus

```graphql
hasBeenShared: Boolean!
hasChanges: Boolean!
version: Int
sharedAt: DateTime
isDetached: Boolean!
state: WorkSharingState!
```

## type WorkFile

```graphql
id: String!
fileName: String!
contentType: String!
size: Long!
description: String
uploadedByMemberId: String!
uploadedAt: DateTime!
origin: WorkFileOrigin
relations: [WorkFileRelation!]!
links: [FileShareLink!]!
isUnresolved: Boolean!
isUnresolvedByAnyone: Boolean!
unresolvedMembers: [WorkMemberName!]!
resolution: WorkResolution
originPartner: Partner
contentUrl: String
```

## type WorkFileOrigin

```graphql
partnerId: String
receivedAt: DateTime!
withdrawnAt: DateTime
```

## type WorkFilePayload

```graphql
result: WorkFileResult!
file: WorkFile
```

## type WorkFileRelation

```graphql
targetType: WorkFileTargetType!
partnerId: String
workId: String
executionScheduleId: String
contractId: String
sharing: WorkFileSharing!
relatedAt: DateTime!
fromOrigin: Boolean!
withdrawnAt: DateTime
reportsToClient: Boolean!
workName: String
schedule: Schedule
```

## type WorkFilterConditions

```graphql
frequencies: [ScheduleFrequency!]!
workName: String
tagValues: [WorkTagValue!]!
isFulfilled: Boolean
statuses: [GenericEntityStatus!]!
derivedTagValues: [WorkTagValue!]!
isInvoiced: Boolean
direction: ContractDirection
hasContractor: Boolean
```

## type WorkMemberName

```graphql
memberId: String!
name: String!
```

## type WorkMessage

```graphql
id: String!
workId: String!
yearMonth: YearMonth
partnerId: String
executionDate: LocalDate
author: WorkMessageAuthor!
to: [WorkMessageParticipant!]!
body: String!
source: WorkMessageSource!
sentAt: DateTime!
version: Int!
revisions: [WorkMessageRevision!]!
retractedAt: DateTime
acknowledgements: [WorkMessageAcknowledgement!]!
isUndelivered: Boolean!
isReceived: Boolean!
arrivedAt: DateTime!
isMine: Boolean!
canAcknowledge: Boolean!
```

## type WorkMessageAcknowledgement

```graphql
participantId: String!
displayName: String!
memberId: String
at: DateTime!
```

## type WorkMessageAuthor

```graphql
participantId: String!
displayName: String!
memberId: String
```

## type WorkMessageParticipant

```graphql
participantId: String!
displayName: String!
memberId: String
```

## type WorkMessagePayload

```graphql
message: WorkMessage!
```

## type WorkMessageRecipient

```graphql
participant: WorkMessageParticipant!
isDefault: Boolean!
```

## type WorkMessageRevision

```graphql
body: String!
replacedAt: DateTime!
```

## type WorkOrigin

```graphql
linkId: String!
organizationId: String!
workId: String!
version: Int!
sourcePartnerSlot: WorkPartnerSlot
displayName: String
isHidden: Boolean!
isLinkRevoked: Boolean!
sourcePartner: Partner
```

## type WorkPayload

```graphql
work: Work!
```

## type WorkQuotaUsage

```graphql
currentCount: Int!
limit: Int!
exceeded: Boolean!
isUnlimited: Boolean!
```

## type WorkReportEntry

```graphql
workId: String!
workName: String!
state: WorkReportState!
dueCount: Int!
reportedCount: Int!
executions: [WorkReportExecution!]!
```

## type WorkReportExecution

```graphql
executionScheduleId: String!
schedule: Schedule!
state: WorkReportState!
files: [WorkReportFile!]!
```

## type WorkReportFile

```graphql
fileId: String!
fileName: String!
isSubmitted: Boolean!
```

## type WorkReportSubmission

```graphql
mode: WorkReportSubmissionMode!
automaticFrom: DateTime
```

## type WorkReportSubmissionsPayload

```graphql
entries: [WorkReportEntry!]!
```

## type WorkResolution

```graphql
member: WorkMemberName
at: DateTime!
```

## type WorkSubmissionEntry

```graphql
workId: String!
workName: String!
role: WorkSubmissionRole!
hasSubmission: Boolean!
status: WorkSubmissionStatus
version: Int
submittedAt: DateTime
senderState: SenderWorkSubmissionState
isUnread: Boolean!
currentSchedules: [Schedule!]!
submittedSchedules: [Schedule!]!
```

## type WorkSubmissionResult

```graphql
workId: String!
version: Int
status: WorkSubmissionResultStatus!
reason: String
```

## type WorkSubmissionsPayload

```graphql
entries: [WorkSubmissionEntry!]!
unreadCount: Int!
isMonthComplete: Boolean!
hasReceivedWork: Boolean!
```

## type WorkTag

```graphql
key: WorkTagKey!
value: WorkTagValue!
```

## type WorkTagAllowedValue

```graphql
id: String!
value: String!
displayName: String!
isRetired: Boolean!
address: String
latitude: Float
longitude: Float
radiusMeters: Int
```

## type WorkTagKey

```graphql
activeAllowedValues: [WorkTagAllowedValue!]!
isValueAllowed(value: String!): Boolean!
id: String!
key: String!
displayName: String!
valueType: WorkTagValueType!
target: TagTarget!
allowedValues: [WorkTagAllowedValue!]!
description: String
status: GenericEntityStatus!
valueOnVisitEnd: String
```

## type WorkTagKeyPayload

```graphql
workTagKey: WorkTagKey!
```

## type WorkTagValue

```graphql
tagKeyId: String!
value: String!
```

## type WorkViewDisplay

```graphql
itemKeys: [WorkViewItemKey!]!
groupByKey: WorkViewItemKey
valueColors: [WorkViewValueColor!]!
```

## type WorkViewItemKey

```graphql
tagKeyId: String
system: WorkViewSystemItem
tagKey: WorkTagKey
```

## type WorkViewValueColor

```graphql
tagKeyId: String
system: WorkViewSystemItem
value: String!
color: WorkViewColor!
```

## type WorkVisit

```graphql
id: String!
workId: String!
executionScheduleId: String!
performer: ActivityPerformer!
executionDate: LocalDate!
startedAt: DateTime
endedAt: DateTime
startedAtCorrected: Boolean!
endedAtCorrected: Boolean!
startTimeSource: ActivityTimeSource
endTimeSource: ActivityTimeSource
startSource: ActivitySource
endSource: ActivitySource
startActivityId: String
endActivityId: String
duplicateStartActivityIds: [String!]!
scheduledTimeFrames: [WorkVisitTimeFrame!]!
scheduledStart: DateTime
scheduledEnd: DateTime
warnings: [ActivityWarning!]!
```

## type WorkVisitTimeFrame

```graphql
start: DateTime!
end: DateTime!
```

## type WorkerRef

```graphql
id: String!
type: WorkerType!
```

## type YearMonth

```graphql
year: Int!
month: Int!
dates: [LocalDate!]!
```

## input AcceptOrganizationLinkInput

```graphql
token: String!
partnerId: String
```

## input AcknowledgeWorkMessageInput

```graphql
id: String!
```

## input ActivityPatchInput

```graphql
occurredAt: DateTime
executionScheduleId: String
kind: ActivityKind
visibility: ActivityVisibility
```

## input AdjustReceivedScheduleInput

```graphql
workId: String!
kind: ExecutionScheduleAdjustmentKind!
yearMonth: YearMonthInput!
adjustedSchedule: ScheduleInput
occurrenceIndex: Int
adjustmentId: String
```

## input ArchiveFacilityInput

```graphql
id: String!
lastReadingMonth: String!
```

## input ArchiveMeterInput

```graphql
id: String!
```

## input AssignRoleToMemberInput

```graphql
memberId: String!
roleId: String!
```

## input BillingItemOverrideInput

```graphql
itemId: String!
quantity: Decimal
unitAmount: Long
note: String
```

## input ByYearsConstraintInput

```graphql
interval: Int!
startYear: Int!
```

## input CancelAbsenceInput

```graphql
id: String!
```

## input CancelInvoiceInput

```graphql
invoiceId: String!
```

## input CheckoutSessionInput

```graphql
productCode: ProductCode!
billingInterval: BillingInterval!
quantity: Int
successUrl: String!
cancelUrl: String!
```

## input ClearMeterValueInput

```graphql
meterId: String!
```

## input ConfirmPushSubscriptionInput

```graphql
endpoint: String!
```

## input ContractItemInput

```graphql
id: String
name: String!
quantity: Decimal!
unit: String!
unitAmount: Long!
taxCategory: TaxCategory
fromMonth: YearMonthInput
toMonth: YearMonthInput
workIds: [String!]
```

## input CorrectWorkActivityInput

```graphql
id: String!
targetId: String!
patch: ActivityPatchInput!
reason: String!
```

## input CreateAdjustmentInput

```graphql
year: Int!
month: Int!
day: Int
workId: String!
adjustedSchedule: ScheduleInput!
```

## input CreateApiKeyInput

```graphql
name: String!
```

## input CreateAssignmentFrameInput

```graphql
workId: String!
name: String!
minimumRequiredPersonMinutesByExecution: Int
minimumRequiredWorkersByExecution: Int
effectiveFrom: LocalDate
```

## input CreateAssignmentInput

```graphql
workId: String!
assignmentFrameId: String!
worker: WorkerRefInput!
scheduleConstraint: ScheduleConstraintInput
```

## input CreateBillingMonthInput

```graphql
year: Int!
month: Int!
```

## input CreateContractInput

```graphql
name: String!
partnerId: String!
direction: ContractDirection!
frequency: ScheduleFrequency!
scheduleConstraint: ScheduleConstraintInput
spot: SpotScheduleInput
paymentTerms: PaymentTermsInput
invoiceSeparately: Boolean
items: [ContractItemInput!]
tags: [WorkTagValueInput!]
billingTagKeyIds: [String!]
internalNote: String
```

## input CreateCustomerOrganizationInput

```graphql
name: String!
```

## input CreateExecutionMonthInput

```graphql
year: Int!
month: Int!
```

## input CreateFacilityInput

```graphql
name: String!
nameReading: String
```

## input CreateFeatureFlagInput

```graphql
key: String!
description: String!
isEnabled: Boolean!
enabledOrganizationIds: [String!]!
enabledRoleIds: [String!]!
```

## input CreateFileShareLinkInput

```graphql
fileId: String!
expiresInDays: Int
purpose: String
recipient: String
```

## input CreateMagicLinkInput

```graphql
memberId: String!
accountRequirements: AccountRequirements
```

## input CreateMemberInput

```graphql
name: String!
managementNo: String
```

## input CreateMeterInput

```graphql
facilityId: String!
meterMonth: String!
meterName: String!
meterNo: String
nameReading: String
```

## input CreateOrganizationInput

```graphql
name: String!
memberName: String!
referralCode: String
```

## input CreatePartnerInput

```graphql
name: String!
```

## input CreateRoleInput

```graphql
name: String!
description: String!
scopePatterns: [String!]!
assignableByRoleIds: [String!]
isInitial: Boolean! = false
```

## input CreateSavedWorkFilterInput

```graphql
target: SavedWorkFilterTarget!
name: String!
conditions: WorkFilterConditionsInput!
display: WorkViewDisplayInput
```

## input CreateShareLinkInput

```graphql
facilityId: String!
meterMonth: String!
```

## input CreateWorkFileShareLinkInput

```graphql
fileId: String!
expiresInDays: Int
purpose: String
recipient: String
```

## input CreateWorkInput

```graphql
name: String
frequency: ScheduleFrequency!
scheduleConstraint: ScheduleConstraintInput
allowFloatingTimeFrame: Boolean
precautionsForResident: String
spot: SpotScheduleInput
tags: [WorkTagValueInput!]
executionTagKeyIds: [String!]
```

## input CreateWorkTagKeyAllowedValueInput

```graphql
value: String
displayName: String!
address: String
latitude: Float
longitude: Float
radiusMeters: Int
```

## input CreateWorkTagKeyInput

```graphql
key: String
displayName: String!
valueType: WorkTagValueType!
allowedValues: [CreateWorkTagKeyAllowedValueInput!]
description: String
target: TagTarget
valueOnVisitEnd: String
```

## input CustomerPortalSessionInput

```graphql
returnUrl: String!
```

## input DayOfWeekSpecInput

```graphql
dayOfWeek: DayOfWeek!
occurrence: Int
```

## input DeleteAdjustmentInput

```graphql
id: String!
```

## input DeleteAssignmentFrameInput

```graphql
workId: String!
id: String!
effectiveUntil: LocalDate
```

## input DeleteAssignmentInput

```graphql
id: String!
changesPast: Boolean
```

## input DeleteBillingAdjustmentInput

```graphql
contractId: String!
month: YearMonthInput!
```

## input DeleteExecutionMonthInput

```graphql
year: Int!
month: Int!
```

## input DeleteMagicLinkInput

```graphql
id: String!
```

## input DeleteMemberInput

```graphql
id: String!
```

## input DeletePartnerInput

```graphql
id: String!
```

## input DeleteWorkInput

```graphql
id: String!
```

## input DetachWorkInput

```graphql
workId: String!
```

## input EditWorkMessageInput

```graphql
id: String!
body: String!
```

## input EndContractShareInput

```graphql
contractId: String!
```

## input ExcludedPeriodInput

```graphql
name: String
startDate: LocalDate!
endDate: LocalDate!
```

## input GeoPointInput

```graphql
latitude: Float!
longitude: Float!
accuracyM: Float
```

## input GrantLifetimeLicenseRequestInput

```graphql
organizationId: String!
productCode: ProductCode!
note: String
```

## input InitializeMonthInput

```graphql
facilityId: String!
meterMonth: String!
force: Boolean!
```

## input InviteOrganizationLinkInput

```graphql
partnerId: String!
```

## input InvoiceFileInput

```graphql
fileBase64: String!
fileName: String!
contentType: String
```

## input IssueInvoiceInput

```graphql
billingIds: [String!]!
number: String
issuedOn: LocalDate
dueDate: LocalDate
file: InvoiceFileInput
```

## input IssueLineLinkCodeInput

```graphql
memberId: String!
```

## input LinkLineAccountFromMessageInput

```graphql
memberId: String!
lineUserId: String!
```

## input LinkLineAccountInput

```graphql
liffId: String!
idToken: String!
code: String!
```

## input MarkWorkConversationReadInput

```graphql
workId: String!
yearMonth: YearMonthInput
partnerId: String
executionDates: [LocalDate!]
upTo: DateTime!
```

## input MarkWorkSubmissionsReadInput

```graphql
partnerId: String!
yearMonth: YearMonthInput!
```

## input NationalHolidayInput

```graphql
date: LocalDate!
name: String!
```

## input OAuthAuthorizationRequestInput

```graphql
clientId: String
redirectUri: String
responseType: String
scope: String
state: String
nonce: String
codeChallenge: String
codeChallengeMethod: String
```

## input OtpSignInInput

```graphql
email: String!
product: Product!
```

## input PaymentTermsInput

```graphql
closingDay: Int!
paymentMonthOffset: Int!
paymentDay: Int!
```

## input RecordMeterValueInput

```graphql
meterId: String!
measureDate: String!
measureValue: Float
meterPhotoUrl: String
measureValueDecimalDigits: Int
removePhoto: Boolean
```

## input RecordReceivedInvoiceInput

```graphql
billingIds: [String!]!
number: String!
statedTaxTotals: [StatedTaxTotalInput!]!
receivedOn: LocalDate
issuedOn: LocalDate
dueDate: LocalDate
file: InvoiceFileInput
```

## input RecordWorkActivityInput

```graphql
id: String!
workId: String!
executionScheduleId: String
kind: ActivityKind!
occurredAt: DateTime!
performer: WorkerRefInput
location: GeoPointInput
visibility: ActivityVisibility! = INTERNAL
isImport: Boolean! = false
```

## input ReflectWorkToPastMonthsInput

```graphql
workId: String!
from: YearMonthInput!
```

## input RegisterAbsenceInput

```graphql
workerId: String!
workerType: WorkerType!
date: LocalDate!
timeFrame: TimeFrameInput!
```

## input RegisterNationalHolidaysInput

```graphql
nationalHolidays: [NationalHolidayInput!]!
```

## input RegisterNewPasskeyInput

```graphql
id: UUID!  # Unique identifier for the passkey request
attestationResponse: String!  # JSON-serialized WebAuthn attestation response from the client
```

## input RegisterOAuthClientInput

```graphql
name: String!
organizationId: String!
redirectUris: [String!]!
```

## input RegisterPushSubscriptionInput

```graphql
app: String!
endpoint: String!
p256dh: String!
auth: String!
deviceName: String!
```

## input ReissueInvoiceInput

```graphql
invoiceId: String!
issuedOn: LocalDate
dueDate: LocalDate
file: InvoiceFileInput
recalculate: Boolean
number: String
receivedOn: LocalDate
statedTaxTotals: [StatedTaxTotalInput!]
```

## input RelateWorkFileInput

```graphql
fileId: String!
target: WorkFileTargetInput!
```

## input RemoveRoleFromMemberInput

```graphql
memberId: String!
roleId: String!
```

## input ResharePartnerWorkDefinitionsInput

```graphql
partnerId: String!
```

## input ResolvePersonConversationInput

```graphql
id: String!
upTo: String!
```

## input ResolveWorkConversationInput

```graphql
workId: String!
yearMonth: YearMonthInput
partnerId: String
executionDates: [LocalDate!]
upTo: DateTime!
```

## input ResolveWorkFilesInput

```graphql
fileIds: [String!]!
```

## input RetireWorkTagKeyInput

```graphql
id: String!
```

## input RetractWorkActivityInput

```graphql
id: String!
targetId: String!
reason: String!
```

## input RetractWorkMessageInput

```graphql
id: String!
```

## input ReviseContractInput

```graphql
id: String!
fromMonth: YearMonthInput
name: String
partnerId: String
frequency: ScheduleFrequency
scheduleConstraint: ScheduleConstraintInput
paymentTerms: PaymentTermsInput
invoiceSeparately: Boolean
items: [ContractItemInput!]
tags: [WorkTagValueInput!]
billingTagKeyIds: [String!]
internalNote: String
share: Boolean
```

## input RevokeApiKeyInput

```graphql
id: String!
```

## input RevokeLifetimeLicenseRequestInput

```graphql
organizationId: String!
productCode: ProductCode!
```

## input RevokeMemberSessionsInput

```graphql
memberId: String!
```

## input RevokeOAuthClientInput

```graphql
clientId: String!
```

## input RevokeOAuthGrantInput

```graphql
id: String!
```

## input RevokeOrganizationLinkInput

```graphql
linkId: String!
```

## input ScheduleConstraintInput

```graphql
months: [Int!]
startDate: LocalDate
endDate: LocalDate
daysOfWeek: [DayOfWeekSpecInput!]
daysOfMonth: [Int!]
excludesNationalHolidays: Boolean
timeFrames: [TimeFrameInput!]
byYears: ByYearsConstraintInput
excludedPeriods: [ExcludedPeriodInput!]
```

## input ScheduleInput

```graphql
date: LocalDate!
timeFrames: [TimeFrameInput!]!
```

## input ScheduleSpotContractInput

```graphql
contractId: String!
occurrences: [SpotOccurrenceInput!]!
changesPastBillings: Boolean
```

## input ScheduleSpotWorkInput

```graphql
workId: String!
occurrences: [SpotOccurrenceInput!]!
```

## input SendWorkMessageInput

```graphql
workId: String!
yearMonth: YearMonthInput
partnerId: String
executionDate: LocalDate
body: String!
to: [String!]
```

## input SetBillingAdjustmentInput

```graphql
contractId: String!
month: YearMonthInput!
skipped: Boolean
itemOverrides: [BillingItemOverrideInput!]
addedItems: [ContractItemInput!]
removedItemIds: [String!]
```

## input SetBillingTagValuesInput

```graphql
contractId: String!
month: YearMonthInput!
values: [WorkTagValueInput!]!
```

## input SetExecutionTagValuesInput

```graphql
workId: String!
month: YearMonthInput!
executionScheduleId: String!
values: [WorkTagValueInput!]!
```

## input SetWorkClientPartnerInput

```graphql
workId: String!
partnerId: String
```

## input SetWorkClientSubmissionInput

```graphql
workId: String!
plan: WorkPlanSubmissionMode
file: WorkReportSubmissionMode
```

## input SetWorkContractorPartnerInput

```graphql
workId: String!
partnerId: String
```

## input SetWorkFileReportsToClientInput

```graphql
fileId: String!
target: WorkFileTargetInput!
reportsToClient: Boolean!
```

## input SetWorkFileSharingInput

```graphql
fileId: String!
target: WorkFileTargetInput!
sharing: WorkFileSharing!
```

## input ShareContractInput

```graphql
contractId: String!
```

## input ShareWorkDefinitionInput

```graphql
workId: String!
partnerId: String!
```

## input SignInWithLineInput

```graphql
liffId: String!
idToken: String!
```

## input SignInWithMagicLinkInput

```graphql
id: String!
```

## input SignInWithPasskeyInput

```graphql
challengeId: String!  # Unique identifier for the passkey sign-in challenge
authenticatorAssertionRawResponse: String!  # JSON-serialized WebAuthn assertion response from the client
```

## input SingInWithOtpInput

```graphql
id: String!
code: String!
```

## input SpotOccurrenceInput

```graphql
id: String
date: LocalDate!
```

## input SpotScheduleInput

```graphql
dates: [LocalDate!]
earliestDate: LocalDate
dueDate: LocalDate
```

## input SpotWindowInput

```graphql
earliestDate: LocalDate
dueDate: LocalDate
```

## input StartOrganizationImpersonationInput

```graphql
targetOrganizationId: String!
```

## input StatedTaxTotalInput

```graphql
taxCategory: TaxCategory!
net: Long!
tax: Long!
```

## input SubmitWorkMonthInput

```graphql
partnerId: String!
yearMonth: YearMonthInput!
workIds: [String!]
```

## input SubmitWorkReportItemInput

```graphql
workId: String!
executionScheduleId: String!
fileIds: [String!]!
```

## input SubmitWorkReportsInput

```graphql
partnerId: String!
items: [SubmitWorkReportItemInput!]!
```

## input TimeFrameInput

```graphql
from: Time!
to: Time!
```

## input UnarchiveFacilityInput

```graphql
id: String!
```

## input UnlinkLineAccountInput

```graphql
memberId: String!
```

## input UnregisterNationalHolidaysInput

```graphql
date: LocalDate!
```

## input UnrelateWorkFileInput

```graphql
fileId: String!
target: WorkFileTargetInput!
```

## input UpdateAbsenceInput

```graphql
id: String!
date: LocalDate
timeFrame: TimeFrameInput
```

## input UpdateAdjustmentInput

```graphql
id: String!
adjustedSchedule: ScheduleInput
```

## input UpdateAssignmentFrameInput

```graphql
workId: String!
id: String!
name: String
minimumRequiredPersonMinutesByExecution: Int
minimumRequiredWorkersByExecution: Int
```

## input UpdateAssignmentInput

```graphql
id: String!
organizationId: String!
workId: String!
assignmentFrameId: String!
worker: WorkerRefInput
scheduleConstraint: ScheduleConstraintInput
effectiveFrom: LocalDate
changesPast: Boolean
```

## input UpdateContractInput

```graphql
id: String!
name: String
partnerId: String
direction: ContractDirection
frequency: ScheduleFrequency
scheduleConstraint: ScheduleConstraintInput
spotWindow: SpotWindowInput
paymentTerms: PaymentTermsInput
invoiceSeparately: Boolean
items: [ContractItemInput!]
tags: [WorkTagValueInput!]
billingTagKeyIds: [String!]
internalNote: String
changesPastBillings: Boolean
```

## input UpdateContractStatusInput

```graphql
id: String!
status: GenericEntityStatus!
changesPastBillings: Boolean
```

## input UpdateFacilityInput

```graphql
id: String!
name: String
nameReading: String
```

## input UpdateFeatureFlagInput

```graphql
featureFlagId: String!
isEnabled: Boolean
enabledOrganizationIds: [String!]
enabledRoleIds: [String!]
description: String
```

## input UpdateLineStaffRichMenuRolesInput

```graphql
roleIds: [String!]!
```

## input UpdateMemberInput

```graphql
id: String!
name: String
managementNo: String
```

## input UpdateMemberStatusInput

```graphql
id: String!
status: GenericEntityStatus!
```

## input UpdateMeterInput

```graphql
id: String!
meterName: String
meterNo: String
nameReading: String
```

## input UpdateOrganizationLineSecretsInput

```graphql
channelAccessToken: String
channelSecret: String
```

## input UpdateOrganizationLineSettingsInput

```graphql
loginChannelId: String
liffId: String
messagingChannelId: String
staffRichMenuId: String
```

## input UpdatePartnerInput

```graphql
id: String!
name: String!
contactMemberIds: [String!]
```

## input UpdatePartnerStatusInput

```graphql
id: String!
status: GenericEntityStatus!
```

## input UpdateRoleInput

```graphql
roleId: String!
name: String
description: String
scopePatterns: [String!]
assignableByRoleIds: [String!]
status: RoleStatus
isInitial: Boolean
```

## input UpdateSavedWorkFilterInput

```graphql
id: String!
name: String
conditions: WorkFilterConditionsInput
display: WorkViewDisplayInput
```

## input UpdateWorkFileInput

```graphql
id: String!
fileName: String
description: String
```

## input UpdateWorkInput

```graphql
id: String!
name: String
frequency: ScheduleFrequency
scheduleConstraint: ScheduleConstraintInput
allowFloatingTimeFrame: Boolean
scheduleEffectiveFrom: LocalDate
detachesRecords: Boolean
precautionsForResident: String
displayName: String
isHidden: Boolean
spotWindow: SpotWindowInput
tags: [WorkTagValueInput!]
executionTagKeyIds: [String!]
contactMemberIds: [String!]
messageMemberIds: [String!]
omitsMessageBodyInMail: Boolean
```

## input UpdateWorkStatusInput

```graphql
id: String!
status: GenericEntityStatus!
```

## input UpdateWorkTagKeyAllowedValueInput

```graphql
id: String
value: String
displayName: String!
address: String
latitude: Float
longitude: Float
radiusMeters: Int
```

## input UpdateWorkTagKeyInput

```graphql
id: String!
displayName: String
description: String
allowedValues: [UpdateWorkTagKeyAllowedValueInput!]
valueOnVisitEnd: String
```

## input UploadFacilityReportTemplateInput

```graphql
facilityId: String!
fileBase64: String!
originalFileName: String!
```

## input UploadMeterPhotoInput

```graphql
meterId: String!
photoBase64: String!
contentType: String!
```

## input UploadPhotoInput

```graphql
photoBase64: String!
contentType: String!
fileName: String!
```

## input UploadSharedFileInput

```graphql
fileBase64: String!
fileName: String!
contentType: String
previewBase64: String
previewContentType: String
```

## input UploadWorkFileInput

```graphql
fileBase64: String!
fileName: String!
contentType: String
description: String
relations: [WorkFileTargetInput!]
shareWithPartners: Boolean
reportsToClient: Boolean
```

## input WithdrawWorkSubmissionInput

```graphql
partnerId: String!
yearMonth: YearMonthInput!
workId: String!
```

## input WorkFileTargetInput

```graphql
targetType: WorkFileTargetType!
partnerId: String
workId: String
executionScheduleId: String
contractId: String
```

## input WorkFilterConditionsInput

```graphql
frequencies: [ScheduleFrequency!]
workName: String
tagValues: [WorkTagValueInput!]
isFulfilled: Boolean
statuses: [GenericEntityStatus!]
derivedTagValues: [WorkTagValueInput!]
isInvoiced: Boolean
direction: ContractDirection
hasContractor: Boolean
```

## input WorkTagValueInput

```graphql
tagKeyId: String!
value: String!
```

## input WorkViewDisplayInput

```graphql
itemKeys: [WorkViewItemKeyInput!]
groupByKey: WorkViewItemKeyInput
valueColors: [WorkViewValueColorInput!]
```

## input WorkViewItemKeyInput

```graphql
tagKeyId: String
system: WorkViewSystemItem
```

## input WorkViewValueColorInput

```graphql
tagKeyId: String
system: WorkViewSystemItem
value: String!
color: WorkViewColor!
```

## input WorkerRefInput

```graphql
id: String!
type: WorkerType!
```

## input YearMonthInput

```graphql
year: Int!
month: Int!
```

## enum AcceptOrganizationLinkResult

```graphql
SUCCESS
NOT_FOUND
EXPIRED
NOT_ACCEPTABLE
SELF_INVITATION
ALREADY_LINKED
```

## enum AccountRequirements

```graphql
REQUIRED
PREFERRED
OPTIONAL
PROHIBITED
```

## enum ActivityActorType

```graphql
MEMBER
API_KEY
```

## enum ActivityKind

```graphql
START
END
CHECKPOINT
REPORT
```

## enum ActivitySource

```graphql
LIFF
API
IMPORT
```

## enum ActivityTimeSource

```graphql
VERIFIED
DEVICE_ONLY
CLOCK_SKEW
```

## enum ActivityVisibility

```graphql
INTERNAL
SHARED_WITH_CLIENT
```

## enum ActivityWarningKind

```graphql
UNMATCHED_SCHEDULE
DATE_MISMATCH
UNASSIGNED
FAR_FROM_SITE
NO_LOCATION
INACCURATE_LOCATION
SENT_LATE
CLOCK_SKEW
DUPLICATE_START
END_WITHOUT_START
SCHEDULE_UNAVAILABLE
OPEN_VISIT
```

## enum ActivityWarningSeverity

```graphql
LOW
MEDIUM
HIGH
```

## enum ApplyLineStaffRichMenuResult

```graphql
SUCCESS
NOT_SET_UP
CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED
ENCRYPTION_NOT_CONFIGURED
LINE_REJECTED
LINE_UNAVAILABLE
```

## enum ApplyPolicy

```graphql
BEFORE_RESOLVER  # Before the resolver was executed.
AFTER_RESOLVER  # After the resolver was executed.
VALIDATION  # The policy is applied in the validation step before the execution.
```

## enum AssignmentFulfillmentStatus

```graphql
UNFULFILLED
FULFILLED
NOT_REQUIRED
```

## enum AuthenticationMethods

```graphql
ONE_TIME_PASS_CODE
PASSKEY
AUTHENTICATOR_APP
MAGIC_LINK
LINE
```

## enum AuthenticatorTransport

```graphql
USB
NFC
BLE
SMART_CARD
HYBRID
INTERNAL
```

## enum BillingInterval

```graphql
MONTHLY
YEARLY
```

## enum BillingMonthStatus

```graphql
INITIALIZING
INITIALIZED
```

## enum ConfirmPushSubscriptionResult

```graphql
CONFIRMED
NOT_FOUND
REMOVED
```

## enum ContractDirection

```graphql
SALES
PURCHASE
```

## enum CreateCustomerOrganizationResult

```graphql
SUCCESS
INVALID_NAME
```

## enum CreateFileShareLinkResult

```graphql
SUCCESS
FILE_NOT_FOUND
MEMBER_SESSION_REQUIRED
```

## enum CreateOrganizationResult

```graphql
SUCCESS
```

## enum DayOfWeek

```graphql
SUNDAY
MONDAY
TUESDAY
WEDNESDAY
THURSDAY
FRIDAY
SATURDAY
```

## enum EndImpersonationResult

```graphql
SUCCESS
SESSION_NOT_FOUND
ALREADY_ENDED
```

## enum ExecutionMonthStatus

```graphql
INITIALIZING
INITIALIZED
```

## enum ExecutionOrigin

```graphql
OWN
RECEIVED
```

## enum ExecutionScheduleAdjustmentKind

```graphql
MOVE
CANCEL
ADD
```

## enum FacilityReportTemplateStatus

```graphql
ACTIVE
ARCHIVED
```

## enum GenericEntityStatus

```graphql
DRAFT
PUBLISHED
ARCHIVED
```

## enum GenericUpdateStatusResult

```graphql
SUCCESS
INVALID_TRANSITION
```

## enum IdentifierRegistration

```graphql
NOT_NEEDED
POSTPONABLE
REQUIRED
```

## enum IdentifierRequirementPriority

```graphql
REQUIRED
OPTIONAL
```

## enum IdentifierType

```graphql
EMAIL
PHONE
PASSKEY
LINE
```

## enum ImpersonationEndReason

```graphql
MANUAL
EXPIRED
SUPERSEDED
```

## enum InitiateOtpSignInStatus

```graphql
SUCCESS
IDENTIFIER_NOT_FOUND
NO_MEMBER_IN_SESSION
IDENTIFIER_USED_BY_ANOTHER_MEMBER
TOO_MANY_REQUESTS
```

## enum InvoiceState

```graphql
ISSUED
CANCELLED
```

## enum IssueLineLinkCodeResult

```graphql
SUCCESS
LINE_NOT_CONFIGURED
MEMBER_NOT_FOUND
MEMBER_ALREADY_LINKED
MEMBER_SESSION_REQUIRED
```

## enum LineBotInfoResult

```graphql
SUCCESS
CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED
ENCRYPTION_NOT_CONFIGURED
LINE_REJECTED
LINE_UNAVAILABLE
```

## enum LineEventDirection

```graphql
INBOUND
OUTBOUND
```

## enum LineStaffRichMenuResult

```graphql
SUCCESS
NOT_SET_UP
CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED
ENCRYPTION_NOT_CONFIGURED
LINE_REJECTED
LINE_UNAVAILABLE
```

## enum LineStaffRichMenuState

```graphql
ATTACHED
OTHER_MENU
NO_MENU
UNKNOWN
```

## enum LinkLineAccountFromMessageResult

```graphql
SUCCESS
LINE_NOT_CONFIGURED
MEMBER_NOT_FOUND
LINE_USER_NOT_FOUND
LINE_ACCOUNT_ALREADY_LINKED
MEMBER_ALREADY_LINKED
MEMBER_SESSION_REQUIRED
RETRY_LATER
```

## enum LinkLineAccountResult

```graphql
SUCCESS
LINE_NOT_CONFIGURED
INVALID_ID_TOKEN
LINE_UNAVAILABLE
INVALID_CODE
CODE_EXPIRED
CODE_ALREADY_USED
LINE_ACCOUNT_ALREADY_LINKED
MEMBER_ALREADY_LINKED
MEMBER_NOT_FOUND
RETRY_LATER
```

## enum NotificationTemplateUsage

```graphql
EMAIL
POSTING
```

## enum OAuthAuthorizationStatus

```graphql
READY
INVALID
REJECTED
ORGANIZATION_MISMATCH
NOT_ALLOWED
APPROVED
```

## enum OrganizationKind

```graphql
CUSTOMER
SYSTEM
```

## enum OrganizationLinkStatus

```graphql
PENDING
ACTIVE
REVOKED
```

## enum OtpValidationResult

```graphql
SUCCESS
INVALID_CODE
CODE_EXPIRED
MAX_ATTEMPTS_EXCEEDED
ATTEMPT_INTERVAL_VIOLATION
USER_HOST_ADDRESS_MISMATCH
IDENTIFIER_USED_BY_ANOTHER_MEMBER
```

## enum OverdueReason

```graphql
NOT_STARTED_AFTER_GRACE
NOT_STARTED_BY_END_OF_DAY
STARTED_UNLINKED
```

## enum PaymentStatus

```graphql
SUCCEEDED
FAILED
```

## enum PersonConversationChannel

```graphql
UNKNOWN
LINE
```

## enum Product

```graphql
PLATFORM
WORKS
METER_READING
```

## enum ProductCode

```graphql
METER_READING
WORKS
```

## enum RegisterNewPasskeyValidationResult

```graphql
SUCCEED
VALIDATION_FAILED
```

## enum RegisterPushSubscriptionResult

```graphql
SUCCESS
INVALID_SUBSCRIPTION
MEMBER_SESSION_REQUIRED
```

## enum ResolvePersonConversationResult

```graphql
SUCCESS
NOT_FOUND
MEMBER_SESSION_REQUIRED
```

## enum RevokeApiKeyResult

```graphql
SUCCESS
NOT_FOUND
ALREADY_REVOKED
```

## enum RoleStatus

```graphql
ACTIVE
INACTIVE
```

## enum SavedWorkFilterTarget

```graphql
EXECUTION_SCHEDULE
WORK_LEDGER
BILLING
```

## enum ScheduleFrequency

```graphql
MONTHLY
DAILY
YEARLY
ONCE
```

## enum SendLineBroadcastResult

```graphql
SUCCESS
PARTIALLY_FAILED
INVALID_RECIPIENTS
INVALID_TEXT
INVALID_ATTACHMENT
MEMBER_SESSION_REQUIRED
LINE_LOGIN_NOT_CONFIGURED
CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED
ENCRYPTION_NOT_CONFIGURED
```

## enum SendLineMessageResult

```graphql
SUCCESS
INVALID_RECIPIENT
INVALID_TEXT
CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED
ENCRYPTION_NOT_CONFIGURED
MEMBER_SESSION_REQUIRED
LINE_REJECTED
LINE_UNAVAILABLE
INVALID_ATTACHMENT
NOT_LINKED
```

## enum SendTestPushNotificationResult

```graphql
SUCCESS
NOT_FOUND
GONE
FAILED
```

## enum SenderWorkSubmissionState

```graphql
UNSUBMITTED
CURRENT
CHANGES_PENDING
SKIPPED
WITHDRAWN
```

## enum SetUpLineStaffRichMenuResult

```graphql
SUCCESS
LIFF_ID_NOT_CONFIGURED
CHANNEL_ACCESS_TOKEN_NOT_CONFIGURED
ENCRYPTION_NOT_CONFIGURED
LINE_REJECTED
LINE_UNAVAILABLE
```

## enum SignInWithLineResult

```graphql
SUCCESS
LINE_NOT_CONFIGURED
INVALID_ID_TOKEN
LINE_UNAVAILABLE
NOT_LINKED
```

## enum SignInWithMagicLinkResult

```graphql
SUCCESS
EXPIRED
```

## enum SignInWithPasskeyValidationResult

```graphql
SUCCEED
VALIDATION_FAILED
CHALLENGE_NOT_FOUND
CHALLENGE_EXPIRED
```

## enum SpotState

```graphql
UNSCHEDULED
SCHEDULED
DONE
```

## enum StartImpersonationResult

```graphql
SUCCESS
TARGET_ORGANIZATION_NOT_FOUND
TARGET_ORGANIZATION_NOT_CUSTOMER
ALREADY_IMPERSONATING
```

## enum SubscriptionStatus

```graphql
ACTIVE
PAST_DUE
CANCELED
TRIALING
UNPAID
INCOMPLETE
INCOMPLETE_EXPIRED
PAUSED
```

## enum TagTarget

```graphql
WORK
EXECUTION
BILLING
CONTRACT
```

## enum TagValueSource

```graphql
UNKNOWN
SCREEN
API
VISIT
```

## enum TaxCategory

```graphql
STANDARD10
REDUCED8
NON_TAXABLE
```

## enum TaxRounding

```graphql
ROUND_DOWN
ROUND_UP
ROUND_HALF_UP
```

## enum TodoSeverity

```graphql
INFO
WARNING
ERROR
```

## enum UnlinkLineAccountResult

```graphql
SUCCESS
MEMBER_NOT_FOUND
NOT_LINKED
```

## enum UpdateLineStaffRichMenuRolesResult

```graphql
SUCCESS
ROLE_NOT_FOUND
```

## enum UpdateOrganizationResult

```graphql
SUCCESS
INVALID_LOGIN_CHANNEL_ID
INVALID_MESSAGING_CHANNEL_ID
LOGIN_CHANNEL_ID_ALREADY_USED
LIFF_ID_ALREADY_USED
INVALID_CHANNEL_ACCESS_TOKEN
INVALID_CHANNEL_SECRET
ENCRYPTION_NOT_CONFIGURED
LOGIN_CHANNEL_ID_IN_USE
INVALID_LIFF_ID
```

## enum UploadSharedFileResult

```graphql
SUCCESS
INVALID_CONTENT
TOO_LARGE
INVALID_FILE_NAME
UNSUPPORTED_TYPE
INVALID_PREVIEW
STORAGE_NOT_CONFIGURED
```

## enum WorkActivityEventType

```graphql
RECORDED
CORRECTED
RETRACTED
```

## enum WorkFileResult

```graphql
SUCCESS
INVALID_CONTENT
TOO_LARGE
INVALID_FILE_NAME
UNSUPPORTED_TYPE
INVALID_TARGET
TARGET_NOT_FOUND
FILE_NOT_FOUND
STORAGE_NOT_CONFIGURED
MEMBER_SESSION_REQUIRED
TOO_MANY
```

## enum WorkFileSharing

```graphql
INTERNAL
SHARED_WITH_PARTNERS
SHARED_WITH_CLIENT
```

## enum WorkFileTargetType

```graphql
PARTNER
WORK
EXECUTION
CONTRACT
```

## enum WorkMessageSource

```graphql
SCREEN
API
MAIL
```

## enum WorkPartnerSlot

```graphql
CLIENT
CONTRACTOR
```

## enum WorkPlanSubmissionMode

```graphql
MANUAL
AUTOMATIC_CHANGES
```

## enum WorkReportState

```graphql
CHANGES_PENDING
UNSUBMITTED
NOT_REPORTED
SUBMITTED
UPCOMING
```

## enum WorkReportSubmissionMode

```graphql
MANUAL
AUTOMATIC
OMITTED
```

## enum WorkSharingState

```graphql
NOT_SHARED
CURRENT
HAS_UNSHARED_CHANGES
DETACHED
ENDED
LINK_REVOKED
```

## enum WorkSubmissionResultStatus

```graphql
SUBMITTED
UNCHANGED
SKIPPED
```

## enum WorkSubmissionRole

```graphql
SENDER
RECEIVER
```

## enum WorkSubmissionStatus

```graphql
SUBMITTED
WITHDRAWN
```

## enum WorkTagValueType

```graphql
ENUM
TEXT
LOCATION
```

## enum WorkViewColor

```graphql
RED
YELLOW
GREEN
BLUE
GRAY
```

## enum WorkViewSystemItem

```graphql
FULFILLED
INVOICED
CLIENT
CONTRACTOR
```

## enum WorkerType

```graphql
INTERNAL
OUTSOURCE
```

## union

```graphql
union IWorker = Member | Partner
```
