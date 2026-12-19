export type TrafficClauseInput = { ipProtocol: 'TCP' | 'UDP'; sourcePortStart: number | null; sourcePortEnd: number | null; destinationPortStart: number; destinationPortEnd: number }
export type TrafficClause = TrafficClauseInput & { clauseIndex: number }
export type PublishClauseInput = { trafficClauses: TrafficClauseInput[] }
export type CreateInteractionInput =
  | ({ sourceComponentId: string; destinationComponentId: string; purpose?: string } & PublishClauseInput)
  | ({ sourceComponentId: string; destinationComponentId: string; purpose?: string } & TrafficClauseInput)
export type DeploymentOption = { displayLabel: string; deploymentId: string; componentId: string; resourceId: string }
export type Options = (NeedPage<NeedOption> & {kind: 'revisions'}) | (NeedPage<DeploymentOption> & {kind: 'source-deployments' | 'destination-deployments'})
export type PolicyRuleDisplay = { participantsLabel: string; applicationLabel: string; sourceResourceLabel: string; destinationResourceLabel: string }
export type Rule = PolicyRuleDisplay & { trafficClauses: TrafficClause[]; displayLabel: string; trafficLabel: string; ipProtocol: 'TCP' | 'UDP'; sourcePortStart: number | null; sourcePortEnd: number | null; destinationPortStart: number; destinationPortEnd: number; ruleId: string; subjectId: string; state: 'ACTIVE' | 'INACTIVE'; subject: Omit<AccessInput, 'connectivityNeedId'>; originatingRequest: AccessRequest; originatingDecision: Decision; connectivityNeedId: string; allowances: Decision[] }
export type RuleSummary = PolicyRuleDisplay & Pick<Rule, 'trafficClauses' | 'ruleId' | 'subjectId' | 'state' | 'subject' | 'displayLabel' | 'trafficLabel' | 'ipProtocol' | 'sourcePortStart' | 'sourcePortEnd' | 'destinationPortStart' | 'destinationPortEnd'> & { sourceResourceId: string; destinationResourceId: string; originatingDecisionId: string; allowanceDecisionIds: string[] }
export type Need = { displayLabel: string; connectivityNeedId: string; processId: string; interactionId: string; componentId: string; businessBasis: string | null; status: 'ACTIVE' | 'RETIRED' }
export type NeedRequestSummary = { requestId: string; status: 'PENDING' | 'ALLOWED' | 'DENIED'; submittedAt: string }
export type NeedDetail = Need & {
  process: BusinessProcess
  interaction: { interactionId: string; applicationId: string | null; applicationName: string | null; name: string }
  participant: Component
  requests: NeedPage<NeedRequestSummary>
}
export type NeedOption = { displayLabel: string; trafficLabel: string; revisionNumber: number; trafficClauses: TrafficClause[]; interactionRevisionId: string; interactionId: string; applicationId: string; sourceComponentId: string; destinationComponentId: string; ipProtocol: string; sourcePortStart: number | null; sourcePortEnd: number | null; destinationPortStart: number; destinationPortEnd: number }
export type NeedPage<T> = { items: T[]; limit: number; offset: number; hasMore: boolean }
export type BusinessProcess = { processId: string; name: string | null; description: string | null; responsibleOrganization: string | null; status: 'ACTIVE' | 'ARCHIVED' }
export type ProcessInput = { name: string; description: string | null; responsibleOrganization: string | null }
export type ProcessUpdate = Partial<ProcessInput>
export type ProcessCollection = { items: BusinessProcess[]; limit: number; offset: number; hasMore: boolean }
export type Application = { applicationId: string; name: string }
export type Component = { componentId: string; applicationId: string; applicationName: string; name: string }
export type InteractionRevision = { interactionRevisionId: string; revisionNumber: number; trafficClauses: TrafficClause[]; ipProtocol: 'TCP' | 'UDP'; sourcePortStart: number | null; sourcePortEnd: number | null; destinationPortStart: number; destinationPortEnd: number; trafficLabel: string }
export type Interaction = { interactionId: string; applicationId: string; purpose: string; applicationName: string; sourceComponentId: string; sourceComponentName: string; destinationComponentId: string; destinationComponentName: string; revisions: InteractionRevision[] }
export type ComponentDeployment = { deploymentId: string; componentId: string; componentName: string; applicationId: string; applicationName: string; resourceId: string; resourceName: string }
export type Resource = { resourceId: string; name: string }
export type ResourceEndpoint = { endpointId: string; resourceId: string; address: string | null; kind: 'HOST' | 'PREFIX' | null }
export type CatalogPage<T> = { items: T[]; limit: number; offset: number; hasMore: boolean }
export type Outcome = 'ALLOWED' | 'DENIED'
export type AccessInput = {
  sourceDeploymentId: string
  destinationDeploymentId: string
  interactionRevisionId: string
  connectivityNeedId: string
}
export type Decision = {
  displayLabel: string;
  decisionId: string; requestId: string; outcome: Outcome
  deciderActorId: string; decidedAt: string; policyRuleId: string | null
}
export type AccessRequest = {
  displayLabel: string;
  listLabel: string; listContext: string; requesterDisplayName: string;
  requestId: string; subjectId: string; status: 'PENDING' | Outcome
  connectivityNeedId: string; subject: Omit<AccessInput, 'connectivityNeedId'>
  submittedAt: string; requesterActorId: string
  admission: { sourceResourceId: string; grantId: string; checkedAt: string }
  decision: Decision | null
}
export type WorkbenchOperand = {
  label?: string
  assertionContext?: string
  interpretation?: string
  fragments: WorkbenchFragment[]
}
export type WorkbenchFragment = {
  id: string
  source: { start: string; end: string }
  destination: { start: string; end: string }
  traffic: { kind: 'tcp' | 'udp'; sourcePorts: { start: number; end: number }; destinationPorts: { start: number; end: number } } | { kind: 'protocol-only'; ipProtocol: number }
}
export type WorkbenchRegion = {
  source: { start: string; end: string }
  destination: { start: string; end: string }
  traffic: WorkbenchFragment['traffic']
  membership: 'onlyA' | 'both' | 'onlyB'
  contributors: { operand: 'a' | 'b'; fragmentId: string }[]
}
export type WorkbenchComparison = {
  comparisonId: string
  semanticVersion: string
  a: WorkbenchOperand
  b: WorkbenchOperand
  regions: WorkbenchRegion[]
}
export type SavedWorkbench = WorkbenchComparison & { resultId: string; name: string; createdAt: string }
export type Collection = { items: AccessRequest[]; limit: number; offset: number; hasMore: boolean }
export class ApiError extends Error {
  constructor(public status: number, public code: string, public localDemo = false) { super(code) }
}
export function message(error: unknown): string {
  if (!(error instanceof ApiError)) return 'Сеть недоступна. Повторите после запуска локального API.'
  if (error.localDemo && error.status === 401) return '401 · Требуется авторизация. Выберите Demo actor.'
  if (error.localDemo && error.status === 403) return '403 · Недостаточно полномочий у выбранного Demo actor.'
  switch (error.status) {
    case 401: return '401 · Credential недействителен или истёк. Введите действующий token.'
    case 403: return '403 · Недостаточно полномочий. Проверьте token и серверные права.'
    case 400: return 'Выбранные объекты не соответствуют друг другу. Проверьте направление, ревизию и потребность.'
    case 422: return 'Проверьте обязательные поля и формат идентификаторов.'
    case 404: return 'Заявка или связанный объект не найдены.'
    case 409: return 'Для заявки уже принято решение. Серверный статус обновлён.'
    default: return 'API не смог выполнить операцию. Повторите попытку.'
  }
}
export function api(token: string, unauthenticated: () => void, demoActor?: string) {
  async function call<T>(path: string, method = 'GET', body?: unknown, raw = false): Promise<T> {
    const response = await fetch(path, {
      method, cache: 'no-store',
      headers: { Accept: 'application/json', ...(demoActor === undefined ? { Authorization: `Bearer ${token}` } : { 'X-NAPMS-Dev': '1', 'X-NAPMS-Demo-Actor': demoActor }), ...(body ? { 'Content-Type': 'application/json' } : {}) },
      ...(body ? { body: JSON.stringify(body) } : {}),
    })
    if (!response.ok) {
      // Only consume the standardized code. Never render/log arbitrary server input.
      const payload = await response.json().catch(() => null)
      if (response.status === 401) unauthenticated()
      throw new ApiError(response.status, typeof payload?.error?.code === 'string' ? payload.error.code : 'API_ERROR', demoActor !== undefined)
    }
    return (raw ? response.blob() : response.json()) as Promise<T>
  }
  return {
    rules: (offset = 0) => call<NeedPage<RuleSummary>>(`/policy-rules?limit=20&offset=${offset}`),
    downloadCurrent: (format: 'json' | 'csv') => call<Blob>(`/policy/export/current?format=${format}`, 'GET', undefined, true),
    rule: (id: string) => call<Rule>(`/policy-rules/${encodeURIComponent(id)}`),
    download: (id: string, format: 'json' | 'csv') => call<Blob>(`/policy/export?ruleId=${encodeURIComponent(id)}&format=${format}`, 'GET', undefined, true),
    requestOptions: (pid: string, nid: string, kind: Options['kind'], revision = '', offset = 0) => call<Options>(`/business-processes/${encodeURIComponent(pid)}/needs/${encodeURIComponent(nid)}/access-request-options?kind=${kind}&limit=20&offset=${offset}${revision ? '&interactionRevisionId=' + encodeURIComponent(revision) : ''}`),
    needs: (id: string, offset = 0) => call<NeedPage<Need>>(`/business-processes/${encodeURIComponent(id)}/needs?limit=20&offset=${offset}`),
    needOptions: (id: string, offset = 0) => call<NeedPage<NeedOption>>(`/business-processes/${encodeURIComponent(id)}/need-options?limit=20&offset=${offset}`),
    createNeed: (id: string, revision: string, businessBasis: string) => call<Need>(`/business-processes/${encodeURIComponent(id)}/needs`, 'POST', { interactionRevisionId: revision, businessBasis }),
    need: (processId: string, needId: string, offset = 0) => call<NeedDetail>(`/business-processes/${encodeURIComponent(processId)}/needs/${encodeURIComponent(needId)}?limit=20&offset=${offset}`),
    updateNeed: (processId: string, needId: string, businessBasis: string) => call<Need>(`/business-processes/${encodeURIComponent(processId)}/needs/${encodeURIComponent(needId)}`, 'PATCH', { businessBasis }),
    setNeedStatus: (processId: string, needId: string, status: Need['status']) => call<Need>(`/business-processes/${encodeURIComponent(processId)}/needs/${encodeURIComponent(needId)}/lifecycle`, 'PATCH', { status }),
    processes: (offset = 0) => call<ProcessCollection>(`/business-processes?limit=20&offset=${offset}`),
    process: (id: string) => call<BusinessProcess>(`/business-processes/${encodeURIComponent(id)}`),
    createProcess: (data: ProcessInput) => call<BusinessProcess>('/business-processes', 'POST', data),
    updateProcess: (id: string, data: ProcessUpdate) => call<BusinessProcess>(`/business-processes/${encodeURIComponent(id)}`, 'PATCH', data),
    setProcessStatus: (id: string, status: BusinessProcess['status']) => call<BusinessProcess>(`/business-processes/${encodeURIComponent(id)}/status`, 'PATCH', { status }),
    applications: (offset = 0, limit = 20) => call<CatalogPage<Application>>(`/applications?limit=${limit}&offset=${offset}`),
    application: (id: string) => call<Application>(`/applications/${encodeURIComponent(id)}`),
    createApplication: (name: string) => call<Application>('/applications', 'POST', { name }),
    components: (applicationId: string, offset = 0, limit = 20) => call<CatalogPage<Component>>(`/applications/${encodeURIComponent(applicationId)}/components?limit=${limit}&offset=${offset}`),
    component: (applicationId: string, id: string) => call<Component>(`/applications/${encodeURIComponent(applicationId)}/components/${encodeURIComponent(id)}`),
    createComponent: (applicationId: string, name: string) => call<Component>(`/applications/${encodeURIComponent(applicationId)}/components`, 'POST', { name }),
    interactions: (applicationId: string, offset = 0, limit = 20) => call<CatalogPage<Interaction>>(`/applications/${encodeURIComponent(applicationId)}/interactions?limit=${limit}&offset=${offset}`),
    interaction: (applicationId: string, id: string) => call<Interaction>(`/applications/${encodeURIComponent(applicationId)}/interactions/${encodeURIComponent(id)}`),
    createInteraction: (applicationId: string, data: CreateInteractionInput) => call<Interaction>(`/applications/${encodeURIComponent(applicationId)}/interactions`, 'POST', data),
    publishInteractionRevision: (applicationId: string, id: string, trafficClauses: TrafficClauseInput[]) => call<Interaction>(`/applications/${encodeURIComponent(applicationId)}/interactions/${encodeURIComponent(id)}/revisions`, 'POST', { trafficClauses }),
    deployments: (offset = 0, limit = 20) => call<CatalogPage<ComponentDeployment>>(`/deployments?limit=${limit}&offset=${offset}`),
    deployment: (id: string) => call<ComponentDeployment>(`/deployments/${encodeURIComponent(id)}`),
    createDeployment: (componentId: string, resourceId: string) => call<ComponentDeployment>('/deployments', 'POST', { componentId, resourceId }),
    resources: (offset = 0, limit = 20) => call<CatalogPage<Resource>>(`/resources?limit=${limit}&offset=${offset}`),
    resource: (id: string) => call<Resource>(`/resources/${encodeURIComponent(id)}`),
    createResource: (name: string) => call<Resource>('/resources', 'POST', { name }),
    resourceEndpoint: (id: string) => call<ResourceEndpoint>(`/resources/${encodeURIComponent(id)}/endpoint`),
    setResourceEndpoint: (id: string, kind: 'HOST' | 'PREFIX', address: string) => call<ResourceEndpoint>(`/resources/${encodeURIComponent(id)}/endpoint`, 'PUT', { kind, address }),
    list: (offset = 0) => call<Collection>(`/access-requests?limit=20&offset=${offset}`),
    request: (id: string) => call<AccessRequest>(`/access-requests/${encodeURIComponent(id)}`),
    create: (data: AccessInput) => call<AccessRequest>('/access-requests', 'POST', data),
    decide: (id: string, outcome: Outcome) => call<Decision>(`/access-requests/${encodeURIComponent(id)}/decision`, 'POST', { outcome }),
    compareWorkbench: (data: { a: WorkbenchOperand; b: WorkbenchOperand }) => call<WorkbenchComparison>('/workbench/comparisons', 'POST', data),
    saveWorkbench: (data: { comparisonId: string; attemptId: string; name: string }) => call<{ resultId: string }>('/workbench/saved-comparisons', 'POST', data),
    workbenchAttempt: (id: string) => call<{ status: 'committed' | 'notRetained' | 'unresolved' | 'accountabilityIncomplete'; resultId?: string }>(`/workbench/save-attempts/${encodeURIComponent(id)}`),
    savedWorkbench: (id: string) => call<SavedWorkbench>(`/workbench/saved-comparisons/${encodeURIComponent(id)}`),
  }
}
export type Client = ReturnType<typeof api>
