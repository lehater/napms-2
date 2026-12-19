import { useEffect, useMemo, useRef, useState, type FormEvent } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import { ApiError, api, message, type Client, type SavedWorkbench, type WorkbenchComparison, type WorkbenchOperand, type WorkbenchRegion } from './api'
import { useDemoProfile } from './DemoProfile'
import { Button } from './components/ui/button'
import { Input } from './components/ui/input'
import ErrorNotice from './components/ErrorNotice'

const exampleA: WorkbenchOperand = {
  label: 'Версия A', interpretation: 'ipv4-traffic-v1',
  fragments: [
    { id: 'A1', source: { start: '192.0.2.10', end: '192.0.2.10' }, destination: { start: '198.51.100.10', end: '198.51.100.10' }, traffic: { kind: 'tcp', sourcePorts: { start: 50000, end: 50000 }, destinationPorts: { start: 80, end: 82 } } },
    { id: 'A2', source: { start: '192.0.2.20', end: '192.0.2.20' }, destination: { start: '198.51.100.10', end: '198.51.100.10' }, traffic: { kind: 'tcp', sourcePorts: { start: 50000, end: 50000 }, destinationPorts: { start: 443, end: 443 } } },
  ],
}
const exampleB: WorkbenchOperand = {
  label: 'Версия B', interpretation: 'ipv4-traffic-v1',
  fragments: [
    { id: 'B1', source: { start: '192.0.2.10', end: '192.0.2.10' }, destination: { start: '198.51.100.10', end: '198.51.100.10' }, traffic: { kind: 'tcp', sourcePorts: { start: 50000, end: 50000 }, destinationPorts: { start: 81, end: 83 } } },
    { id: 'B2', source: { start: '192.0.2.20', end: '192.0.2.20' }, destination: { start: '198.51.100.10', end: '198.51.100.10' }, traffic: { kind: 'tcp', sourcePorts: { start: 50000, end: 50000 }, destinationPorts: { start: 443, end: 443 } } },
  ],
}
const json = (value: WorkbenchOperand) => JSON.stringify(value, null, 2)
type Side = 'a' | 'b'
type Filters = { protocol: string; source: string; sourcePort: string; destination: string; destinationPort: string }
const emptyFilters: Filters = { protocol: '', source: '', sourcePort: '', destination: '', destinationPort: '' }
type PendingSave = { attemptId: string; comparisonId: string; name: string }

function safeMessage(error: unknown) {
  if (error instanceof ApiError) {
    if (error.code === 'INVALID_INPUT' || error.code === 'UNSUPPORTED_SEMANTICS' || error.code === 'INCOMPATIBLE_OPERANDS') return 'Набор пуст или содержит неподдерживаемые либо некорректные данные. Проверьте JSON целиком; частичное сравнение не выполнено.'
    if (error.code === 'EVALUATION_LIMIT') return 'Точное сравнение превышает ограничение пилота. Списки не были сравнены.'
    if (error.code === 'SAVE_UNRESOLVED') return 'Ответ сохранения не подтверждён. Проверьте или повторите ту же попытку.'
    if (error.code === 'COMPARISON_UNAVAILABLE') return 'Это сравнение больше нельзя сохранить. Выполните сравнение заново.'
    if (error.code === 'ATTEMPT_CONFLICT') return 'Идентификатор попытки уже связан с другим запросом.'
    if (error.code === 'ACCOUNTABILITY_INCOMPLETE') return 'Состояние сохранения требует сверки. Не начинайте новую попытку с другим идентификатором.'
    if (error.status === 404) return 'Результат не найден или недоступен этому оператору.'
  }
  return message(error)
}

function ipNumber(value: string): number | null {
  const parts = value.split('.')
  if (parts.length !== 4 || parts.some(part => !/^\d{1,3}$/.test(part) || Number(part) > 255)) return null
  return parts.reduce((value, part) => value * 256 + Number(part), 0)
}
function parseFilter(value: string, address = false): [number, number] | null {
  const parts = value.trim().split('-').map(part => part.trim())
  if (parts.length > 2 || parts.some(part => !part)) return null
  const low = address ? ipNumber(parts[0]) : /^\d+$/.test(parts[0]) ? Number(parts[0]) : null
  const high = address ? ipNumber(parts[1] ?? parts[0]) : parts[1] === undefined ? low : /^\d+$/.test(parts[1]) ? Number(parts[1]) : null
  if (low === null || high === null || low > high || (address ? high > 0xffffffff : high > 65535)) return null
  return [low, high]
}
function overlaps(a: [number, number], b: [number, number]) { return a[0] <= b[1] && b[0] <= a[1] }
function protocol(region: WorkbenchRegion) {
  if (region.traffic.kind === 'protocol-only') return `IP protocol ${region.traffic.ipProtocol}`
  return region.traffic.kind.toUpperCase()
}
function interval(start: string | number, end: string | number) { return start === end ? String(start) : `${start}–${end}` }
function rowMatches(region: WorkbenchRegion, filters: Filters): boolean {
  if (filters.protocol.trim() && protocol(region).toLowerCase() !== filters.protocol.trim().toLowerCase()) return false
  for (const [value, field, address] of [
    [filters.source, 'source', true], [filters.destination, 'destination', true],
  ] as const) {
    if (!value.trim()) continue
    const sought = parseFilter(value, address), actual = parseFilter(`${region[field].start}-${region[field].end}`, true)
    if (!sought || !actual || !overlaps(sought, actual)) return false
  }
  for (const [value, field] of [[filters.sourcePort, 'sourcePorts'], [filters.destinationPort, 'destinationPorts']] as const) {
    if (!value.trim()) continue
    if (region.traffic.kind === 'protocol-only') return false
    const sought = parseFilter(value), actual = parseFilter(`${region.traffic[field].start}-${region.traffic[field].end}`)
    if (!sought || !actual || !overlaps(sought, actual)) return false
  }
  return true
}
function validProtocolFilter(value: string) {
  const filter = value.trim()
  return !filter || /^(tcp|udp)$/i.test(filter) || /^ip protocol (?:\d|\d\d|[01]\d\d|2[0-4]\d|25[0-5])$/i.test(filter)
}

export default function Workbench() {
  const profile = useDemoProfile()
  const [token, setToken] = useState('')
  const [tokenDraft, setTokenDraft] = useState('')
  const [notice, setNotice] = useState('')
  const manualClient = useMemo(() => api(token, () => { setToken(''); setNotice('401 · Credential недействителен или истёк. Введите действующий token.') }), [token])
  const client: Client | null = profile.client ?? manualClient
  const [params, setParams] = useSearchParams()
  const resultRef = params.get('resultId')
  const [aText, setAText] = useState(() => json(exampleA))
  const [bText, setBText] = useState(() => json(exampleB))
  const [comparison, setComparison] = useState<WorkbenchComparison | null>(null)
  const [saved, setSaved] = useState<SavedWorkbench | null>(null)
  const [confirmedResultRef, setConfirmedResultRef] = useState('')
  const [busy, setBusy] = useState(false)
  const [loadingResult, setLoadingResult] = useState(false)
  const [error, setError] = useState('')
  const [feedback, setFeedback] = useState('')
  const [name, setName] = useState('Сравнение версий A и B')
  const [openId, setOpenId] = useState('')
  const [group, setGroup] = useState('all')
  const [filters, setFilters] = useState<Filters>(emptyFilters)
  const [pendingEdit, setPendingEdit] = useState<{ side: Side; value: string } | null>(null)
  const [pendingSave, setPendingSave] = useState<PendingSave | null>(null)
  const [saveBusy, setSaveBusy] = useState(false)
  const [saveState, setSaveState] = useState('')
  const lastLoaded = useRef('')

  useEffect(() => {
    if (!client || !resultRef || lastLoaded.current === resultRef) return
    let active = true
    setLoadingResult(true); setError(''); setFeedback('')
    client.savedWorkbench(resultRef).then(result => {
      if (!active) return
      lastLoaded.current = resultRef
      setSaved(result); setConfirmedResultRef(result.resultId); setComparison(result); setAText(json(result.a)); setBText(json(result.b)); setName(result.name)
      setFeedback(`Открыт сохранённый результат «${result.name}». Показана исходная фиксация сравнения.`)
    }).catch(reason => {
      if (!active) return
      setSaved(null); setComparison(null); setError(safeMessage(reason))
    }).finally(() => { if (active) setLoadingResult(false) })
    return () => { active = false }
  }, [client, resultRef])

  function changeEditor(side: Side, value: string) {
    if (pendingSave) { setError('Сначала проверьте или повторите ту же попытку сохранения. Списки пока защищены.'); return }
    if (confirmedResultRef && !saved) { setError('Сохранение подтверждено. Откройте этот результат перед началом нового сравнения.'); return }
    if (comparison && !saved && !pendingSave) { setPendingEdit({ side, value }); return }
    if (side === 'a') setAText(value); else setBText(value)
  }
  async function compareLists(event: FormEvent) {
    event.preventDefault(); setBusy(true); setError(''); setFeedback(''); setSaveState(''); setPendingSave(null)
    try {
      const a = JSON.parse(aText) as WorkbenchOperand, b = JSON.parse(bText) as WorkbenchOperand
      const result = await client!.compareWorkbench({ a, b })
      setComparison(result); setSaved(null); setConfirmedResultRef(''); setGroup('all'); setFilters(emptyFilters); setPendingEdit(null)
      setParams({}); setFeedback('Сравнение рассчитано полностью. Списки не изменены.')
    } catch (reason) {
      setError(reason instanceof SyntaxError ? 'JSON не разобран. Исправьте текст; результат не обновлён.' : safeMessage(reason))
    } finally { setBusy(false) }
  }
  async function loadResult(id: string, confirmation?: string) {
    const value = id.trim()
    if (!value) return
    setLoadingResult(true); setError(''); setFeedback('')
    try {
      const result = await client!.savedWorkbench(value)
      lastLoaded.current = result.resultId
      setSaved(result); setConfirmedResultRef(result.resultId); setComparison(result); setAText(json(result.a)); setBText(json(result.b)); setName(result.name)
      setPendingSave(null); setSaveState(''); setPendingEdit(null); setGroup('all'); setFilters(emptyFilters)
      setParams({ resultId: result.resultId }); setFeedback(confirmation ?? `Открыт сохранённый результат «${result.name}». Показана исходная фиксация сравнения.`)
    } catch (reason) { setError(safeMessage(reason)) }
    finally { setLoadingResult(false) }
  }
  async function saveResult(event?: FormEvent) {
    event?.preventDefault()
    if (!comparison || !client || !name.trim()) return
    setSaveBusy(true); setError(''); setSaveState('')
    const attempt = pendingSave ?? { attemptId: crypto.randomUUID().replaceAll('-', ''), comparisonId: comparison.comparisonId, name: name.trim() }
    setPendingSave(attempt)
    try {
      const response = await client.saveWorkbench(attempt)
      setPendingSave(null); setSaveState('Сохранение подтверждено сервером.')
      setConfirmedResultRef(response.resultId)
      setParams({ resultId: response.resultId }); setOpenId(response.resultId)
      await loadResult(response.resultId)
    } catch (reason) {
      if (reason instanceof ApiError && ['COMPARISON_UNAVAILABLE', 'ATTEMPT_CONFLICT'].includes(reason.code)) {
        setPendingSave(null); setError(safeMessage(reason))
      } else {
        setSaveState('Ответ не получен. Не создавайте новую попытку: проверьте или повторите эту же.')
        setError(safeMessage(reason))
      }
    } finally { setSaveBusy(false) }
  }
  async function checkSaveAttempt() {
    if (!pendingSave || !client) return
    setSaveBusy(true); setError('')
    try {
      const attempt = await client.workbenchAttempt(pendingSave.attemptId)
      if (attempt.status === 'committed' && attempt.resultId) {
        setPendingSave(null); setSaveState('Сохранённый результат найден по исходной попытке.')
        setConfirmedResultRef(attempt.resultId)
        setOpenId(attempt.resultId); await loadResult(attempt.resultId, 'Сохранённый результат найден по исходной попытке.')
      } else if (attempt.status === 'unresolved') {
        setSaveState('Сервер пока не подтвердил результат. Можно безопасно повторить ту же попытку.')
      } else if (attempt.status === 'notRetained') {
        setPendingSave(null); setSaveState('Сервер подтвердил, что результат не сохранён. Выполните сравнение заново.')
      } else {
        setError('Состояние сохранения требует сверки. Повторите проверку позже; новая попытка не создана.')
      }
    } catch (reason) { setError(safeMessage(reason)) }
    finally { setSaveBusy(false) }
  }
  const invalidFilter = useMemo(() => {
    if (!validProtocolFilter(filters.protocol)) return 'protocol'
    for (const [key, value] of Object.entries(filters)) {
      if (!value.trim() || key === 'protocol') continue
      if (!parseFilter(value, key === 'source' || key === 'destination')) return key
    }
    return ''
  }, [filters])
  const regions = comparison?.regions ?? []
  const visible = regions.filter(region => {
    if (group === 'onlyA' && region.membership !== 'onlyA') return false
    if (group === 'both' && region.membership !== 'both') return false
    if (group === 'onlyB' && region.membership !== 'onlyB') return false
    return rowMatches(region, filters)
  })
  const fragmentLabels = (side: Side) => new Map((comparison?.[side]?.fragments ?? []).map(fragment => [fragment.id, fragment.id]))
  const labelA = comparison?.a.label || 'A', labelB = comparison?.b.label || 'B'

  if (!profile.enabled && !token) return <>
    <nav className="ux-breadcrumbs" aria-label="Breadcrumbs"><Link to="/">NAPMS</Link><span>/</span><span aria-current="page">Workbench</span></nav>
    <header className="ux-heading"><h1>Сравнить наборы</h1><p>Для локального API введите credential оператора. Credential хранится только в памяти вкладки.</p></header>
    <form className="wb-auth" onSubmit={event => { event.preventDefault(); setToken(tokenDraft.trim()); setTokenDraft(''); setNotice('') }}>
      <label htmlFor="wb-token">Bearer token</label><Input id="wb-token" type="password" autoComplete="off" required value={tokenDraft} onChange={event => setTokenDraft(event.target.value)} />
      <Button type="submit" disabled={!tokenDraft.trim()}>Применить token</Button>
      <ErrorNotice text={notice} />
    </form>
  </>

  return <div className="wb">
    <nav className="ux-breadcrumbs" aria-label="Breadcrumbs"><Link to="/">NAPMS</Link><span>/</span><span aria-current="page">Workbench</span></nav>
    <header className="ux-heading"><h1>Сравнить наборы</h1><p>Сравните два нормализованных списка, проверьте вклад исходных строк и сохраните результат для повторного открытия.</p></header>
    <ErrorNotice text={error} />
    {feedback && <p className="wb-status" role="status">{feedback}</p>}
    {profile.error && <p role="alert" className="wb-status wb-error">{profile.error}</p>}
    {profile.enabled && !profile.ready && <p role="status">Подключение local-demo…</p>}
    {client && <>
      <form className="wb-operands" onSubmit={compareLists}>
        {(['a', 'b'] as const).map(side => <section className="wb-operand" key={side}>
          <label htmlFor={`wb-${side}`}>{side === 'a' ? 'Список A' : 'Список B'} · {side === 'a' ? labelA : labelB}</label>
          <p>Нормализованный JSON; фрагменты должны иметь уникальные ID внутри списка.</p>
          <textarea id={`wb-${side}`} spellCheck={false} disabled={!!pendingSave || !!pendingEdit || (!!confirmedResultRef && !saved)} value={side === 'a' ? aText : bText} onChange={event => changeEditor(side, event.target.value)} aria-label={`Нормализованный JSON списка ${side.toUpperCase()}`} />
        </section>)}
        <div className="wb-compare-actions"><Button type="submit" disabled={busy || loadingResult || !!pendingSave}>{busy ? 'Сравнение…' : 'Сравнить списки'}</Button><span>Целиком или явный отказ: частичного результата нет.</span></div>
      </form>
      {pendingEdit && <section className="wb-confirm" role="group" aria-label="Изменение несохранённого сравнения">
        <p>Это изменение заменит результат, который ещё не сохранён. Сохраните его ниже, отмените изменение или явно отбросьте результат.</p>
        <div className="wb-actions">
          <Button type="button" variant="outline" onClick={() => setPendingEdit(null)}>Отменить изменение</Button>
          <Button type="button" variant="destructive" disabled={!!pendingSave} onClick={() => { (pendingEdit.side === 'a' ? setAText : setBText)(pendingEdit.value); setPendingEdit(null); setComparison(null); setSaved(null); setParams({}); setFeedback('Несохранённый результат отброшен по вашему выбору.') }}>Отбросить результат и изменить список</Button>
          {saved && <Button type="button" variant="outline" onClick={() => { (pendingEdit.side === 'a' ? setAText : setBText)(pendingEdit.value); setPendingEdit(null); setComparison(null); setSaved(null); setParams({}) }}>Продолжить редактирование</Button>}
          {!saved && <Button type="button" variant="outline" onClick={() => document.getElementById('wb-name')?.focus()}>Перейти к сохранению</Button>}
        </div>
        {pendingSave && <p>Сначала разрешите исходную попытку сохранения. Пока исход неизвестен, результат и списки защищены.</p>}
      </section>}
      <section className="wb-open" aria-label="Открыть сохранённый результат">
        <form onSubmit={event => { event.preventDefault(); void loadResult(openId) }}>
          <label htmlFor="wb-result-id">Открыть сохранённый результат по ID</label>
          <Input id="wb-result-id" value={openId} onChange={event => setOpenId(event.target.value)} placeholder="ID сохранённого результата" />
          <Button type="submit" variant="outline" disabled={!openId.trim() || loadingResult}>Открыть результат</Button>
        </form>
        {resultRef && <p>Ссылка на результат: <Link to={`/workbench/compare?resultId=${encodeURIComponent(resultRef)}`}>открыть снова</Link></p>}
      </section>
      {pendingSave && <section className="wb-confirm" aria-label="Неопределённый исход сохранения">
        <p>{saveState || 'Исход сохранения не подтверждён.'} Попытка: <code>{pendingSave.attemptId}</code></p>
        <div className="wb-actions"><Button type="button" variant="outline" disabled={saveBusy} onClick={checkSaveAttempt}>Проверить эту попытку</Button><Button type="button" disabled={saveBusy || !comparison} onClick={() => void saveResult()}>{saveBusy ? 'Проверка…' : 'Повторить ту же попытку'}</Button></div>
      </section>}
      {confirmedResultRef && !saved && <section className="wb-status" role="status" aria-label="Сохранённый результат подтверждён">
        Сохранение подтверждено сервером. Откройте сохранённый результат по ID {confirmedResultRef}; исход сравнения защищён от изменения.
        <Button type="button" variant="outline" disabled={loadingResult} onClick={() => void loadResult(confirmedResultRef)}>Открыть подтверждённый результат</Button>
      </section>}
      {loadingResult && <section className="wb-result" aria-label="Загрузка результата"><p role="status">Открытие сохранённого результата…</p></section>}
      {comparison && !loadingResult && <>
        <section className="wb-result" aria-label="Результат сравнения">
          <div className="wb-result-head"><div><h2>{saved?.name ?? (confirmedResultRef ? name : 'Результат сравнения')}</h2><p>{saved ? `Сохранён ${new Date(saved.createdAt).toLocaleString()} · ${saved.resultId}` : confirmedResultRef ? `Сохранённый результат · ${confirmedResultRef}` : `Несохранённое сравнение · ${comparison.comparisonId}`}</p></div><strong>{visible.length} / {regions.length} секторов</strong></div>
          {regions.length === 0 && <p className="wb-empty" role="status">Валидный пустой результат: у обоих списков нет покрытия.</p>}
          <div className="wb-filters" aria-label="Фильтры секторов">
            <label>Группа<select aria-label="Группа секторов" value={group} onChange={event => setGroup(event.target.value)}><option value="all">Все</option><option value="onlyA">Только A</option><option value="both">Общие</option><option value="onlyB">Только B</option></select></label>
            <label>Протокол<input aria-label="Фильтр: протокол" value={filters.protocol} placeholder="TCP, UDP или IP protocol N" onChange={event => setFilters({ ...filters, protocol: event.target.value })} /></label>
            <label>Адрес источника<input aria-label="Фильтр: адрес источника" value={filters.source} placeholder="IPv4 или диапазон" onChange={event => setFilters({ ...filters, source: event.target.value })} /></label>
            <label>Порт источника<input aria-label="Фильтр: порт источника" value={filters.sourcePort} placeholder="Порт или диапазон" onChange={event => setFilters({ ...filters, sourcePort: event.target.value })} /></label>
            <label>Адрес назначения<input aria-label="Фильтр: адрес назначения" value={filters.destination} placeholder="IPv4 или диапазон" onChange={event => setFilters({ ...filters, destination: event.target.value })} /></label>
            <label>Порт назначения<input aria-label="Фильтр: порт назначения" value={filters.destinationPort} placeholder="Порт или диапазон" onChange={event => setFilters({ ...filters, destinationPort: event.target.value })} /></label>
            <Button type="button" variant="outline" onClick={() => { setFilters(emptyFilters); setGroup('all') }}>Сбросить фильтры</Button>
          </div>
          {invalidFilter && <p className="wb-error" role="alert">Некорректный фильтр. Исправьте диапазон IPv4 или порт; это не пустое совпадение.</p>}
          {!invalidFilter && visible.length === 0 && regions.length > 0 && <p className="wb-empty" role="status">Нет секторов под эти фильтры. Полный сохранённый результат не изменён.</p>}
          {visible.length > 0 && <div className="wb-table-scroll"><table className="wb-table"><thead><tr><th>Протокол</th><th>Источник</th><th>Порт источника</th><th>Назначение</th><th>Порт назначения</th><th title={labelA} aria-label={`Вклад A · ${labelA}`}>A</th><th title={labelB} aria-label={`Вклад B · ${labelB}`}>B</th><th>Исходные строки</th></tr></thead><tbody>
            {visible.map((region, index) => {
              const aSources = region.contributors.filter(source => source.operand === 'a').map(source => fragmentLabels('a').get(source.fragmentId) ?? source.fragmentId)
              const bSources = region.contributors.filter(source => source.operand === 'b').map(source => fragmentLabels('b').get(source.fragmentId) ?? source.fragmentId)
              const traffic = region.traffic
              return <tr key={`${index}-${region.membership}`}><td>{protocol(region)}</td><td>{interval(region.source.start, region.source.end)}</td><td>{traffic.kind === 'protocol-only' ? 'Не применимо' : interval(traffic.sourcePorts.start, traffic.sourcePorts.end)}</td><td>{interval(region.destination.start, region.destination.end)}</td><td>{traffic.kind === 'protocol-only' ? 'Не применимо' : interval(traffic.destinationPorts.start, traffic.destinationPorts.end)}</td><td>{aSources.length ? '✓' : '—'}</td><td>{bSources.length ? '✓' : '—'}</td><td><details><summary>{[...aSources.map(id => `A:${id}`), ...bSources.map(id => `B:${id}`)].join(', ') || 'Нет строк'}</summary><p>{labelA}: {aSources.join(', ') || 'нет вкладов'}; {labelB}: {bSources.join(', ') || 'нет вкладов'}</p></details></td></tr>
            })}
          </tbody></table></div>}
        </section>
        {!saved && !confirmedResultRef && <form className="wb-save" onSubmit={saveResult}>
          <label htmlFor="wb-name">Имя результата</label><Input id="wb-name" maxLength={300} value={name} onChange={event => setName(event.target.value)} required />
          <Button type="submit" disabled={!name.trim() || saveBusy || !!pendingSave}>{saveBusy ? 'Сохранение…' : 'Сохранить результат'}</Button>
          {saveState && <p role="status">{saveState}</p>}
        </form>}
        {saved && <p className="wb-status" role="status">Результат сохранён полностью. <Link to={`/workbench/compare?resultId=${encodeURIComponent(saved.resultId)}`}>Постоянная ссылка</Link></p>}
      </>}
      {!comparison && !loadingResult && !error && <section className="wb-empty" aria-label="Состояние Workbench"><p>Сначала сравните два списка. Можно начать с примера в редакторах выше.</p></section>}
    </>}
  </div>
}
