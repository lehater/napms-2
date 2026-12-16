# NAPMS 2.0 — SDLC Quality & Harness Improvement Roadmap

**Статус:** SDLC-01/02/03 завершены; SDLC-04 — исторические исследования сохранены, A/B-подготовка PR #17 закрыта без запуска. Текущий приоритет — реализация принятых продуктовых срезов и адресные Quality Escapes.
**Актуализировано:** 2026-12-16.
**Источник истины:** GitHub `main` этого репозитория; актуальное состояние задач — GitHub Issues по ссылкам ниже.

## Назначение и критерий успеха

Инженерный процесс NAPMS улучшается по подтверждённым проблемам реальных вертикальных срезов. Принятые продуктовые задачи остаются приоритетом; отдельные исследования или эксперименты не задерживают их без доказанной необходимости.

Цель: использовать цикл **разработка → проверка → обнаруженный дефект → анализ причины → минимальное исправление процесса или теста → review**.

Разделять:
1. **Качество результата**: корректность кода, тесты, типизация, безопасность, соответствие OpenSpec.
2. **Качество процесса**: успешность PR/CI, длительность, повторные итерации, причины ошибок, эффективность работы Codex/Harness.
3. **Улучшение Harness**: изменение инструкций/Skills/workflow **только при подтверждённой процессной причине**; по умолчанию опираться на доступные исследования и регрессионные проверки, а не новые A/B-прогоны.

**Проверяемый результат:** у предлагаемого изменения есть конкретный исходный дефект, подтверждение причины, минимальный объём, проверяемые критерии и независимое review. Отдельные A/B эксперименты с моделями не требуются; решение «не менять Harness» допустимо.

## Проверенная исходная точка

- **PR #3**: дистилляция требований/домена/первого среза — [PR #3](https://github.com/lehater/napms-2/pull/3).
- **PR #4**: принятый OpenSpec change `first-access-policy-slice` — [PR #4](https://github.com/lehater/napms-2/pull/4).
- **PR #5**: реализация FastAPI + SQLite — [PR #5](https://github.com/lehater/napms-2/pull/5). Пройдено 60 pytest, AC-01…AC-08; ручной Swagger smoke-test подтверждён владельцем.
- **PR #6**: синхронизированы четыре основные OpenSpec-спецификации (19 требований, 41 сценарий), change архивирован, 17/17 задач завершены — [PR #6](https://github.com/lehater/napms-2/pull/6), merge commit `df9c6d0560df208d8850905985012b186ad28b20`.
- **PR #12**: приняты базовые Quality Gates — [PR #12](https://github.com/lehater/napms-2/pull/12), merge commit `a3d4acff0314c75b65fe04e736b0a41d95eda872`; [Issue #7](https://github.com/lehater/napms-2/issues/7) закрыт. Измерения: 60 pytest PASS, 324/341 statements (95%) coverage, Ruff core 0 (blocking), Ruff extended 19 / format 10 файлов / Pyright 8 (advisory). [Baseline](quality-gates-baseline.md).
- Исходная реализация — **локальный dev/test**, не production-система. Текущий `Verify` запускает pytest+coverage, Ruff core (blocking), три advisory quality-проверки и `openspec validate --all --strict`.
- Принятые спецификации: [openspec/specs](../../openspec/specs/); завершённый change: [архив](../../openspec/changes/archive/2026-11-07-first-access-policy-slice/). Текущая архитектура: [design.md](../../openspec/changes/archive/2026-11-07-first-access-policy-slice/design.md).

Эти результаты — **baseline продукта**. Они ещё **не доказывают** качество или улучшение агентного SDLC.

## Очередь задач и порядок

| Порядок | Issue | Назначение | Результат / gate |
|---|---|---|---|
| 1 — готово | [#7 — Quality Gates](https://github.com/lehater/napms-2/issues/7) | Ruff, Pyright, coverage; минимальная оценка security-проверок | PR #12 merged; baseline и quality gates в CI |
| 2 — готово | [#8 — SDLC Observability](https://github.com/lehater/napms-2/issues/8) | Метрики PR/CI/retries и доступных агентных артефактов | PR #14 merged; Issue закрыт |
| 3 — готово | [#9 — DeepEval spike](https://github.com/lehater/napms-2/issues/9) | Проверка дополнительной ценности agent evals | PR #15 merged; Issue закрыт; не принят обязательный LLM-judge gate |
| 4 — пересмотрен | [#10 — Harness Improvement Loop](https://github.com/lehater/napms-2/issues/10) | Анализ подтверждённых Quality Escapes и ограниченные изменения процесса | PR #16/#17 закрыты без внедрения A/B; Issue #10 закрыт как completed |

SDLC-01/02/03 завершены; экспериментальная подготовка SDLC-04 закрыта. Issue #10 закрыт как completed; дальнейшие адресные улучшения процесса оформляются отдельно по подтверждённой потребности, не блокируя новые продуктовые срезы.

Ссылки на Issues содержат **конкретные требования и критерии завершения**. Этот документ определяет цель, порядок и границы; текущий статус работы смотреть в Issues и PR, а не по истории чатов.

## Маршрутизация задач и стоимость исполнения

**Координатор выбирает исполнителя для каждой задачи до её делегирования.** Выбор определяется нужными инструментами, сложностью и расходом ограниченных ресурсов; не запускать Codex CLI по умолчанию.

| Исполнитель | Ответственность | Когда использовать |
|---|---|---|
| **Управляющий чат с GitHub-подключением** | Планирование, ревью diff и CI, критические решения, GitHub Issues, документация, PR и согласованный merge | Есть доступ к репозиторию и задачу можно завершить через GitHub без локального shell |
| **Отдельный исследовательский чат** | Глубокое исследование инструментов/методик, сравнения, проектирование метрик/evals, независимое второе мнение | Не требуется локальное выполнение; задача ограничена конкретным вопросом и результатом |
| **Локальная среда разработки (например, Codex CLI)** | Работа с checkout, локальными файлами, командами и тестами | Нужны локальный код, зависимости или фактическое исполнение; запуск в среде с требуемыми инструментами и доступом |
| **GitHub Actions** | Детерминированные автоматические проверки, повторяемые измерения и результаты CI | После PR/push; не заменять на самоотчёт агента |
| **Владелец** | Продуктовые и архитектурные развилки, доступ к физической машине/Swagger, финальное решение при рисках | Только когда без человека нельзя подтвердить результат |

**Перед передачей задачи координатор в существующем Issue/PR handoff фиксирует ожидаемый outcome, источник истины, необходимые capability, подходящий runtime, подходящую модель и reasoning mode, а также границу сессии.** Выбирать минимально достаточную модель/режим по требованиям задачи и доступу исполнителя; Reasoning и Effort остаются классификацией задачи, а не фиксированными настройками модели. Детерминированную работу по возможности выполнять без LLM. Для GitHub-only задач использовать подключённую среду, если её подтверждённые операции достаточны; для кода и тестов — локальную среду с нужным checkout и зависимостями; для обслуживания host service — только среду с проверенным доступом. Если подходящей capability нет, вернуть ограниченный handoff способному оператору без широкого поиска среды.

Граница сессии следует outcome, а не каждому ходу: независимая задача получает новый scope/session и handoff; продолжение того же outcome возобновляет связную работу, если контекст полезен; ограниченный refinement batch считается одной задачей и не требует отдельной сессии на каждый child Issue. При включённом tracing новая attempt получает новый runId по существующей процедуре; возобновление той же attempt сохраняет runId, даже если handoff начинается в другой сессии. Без включённого tracing дополнительный шаг не нужен. См. [orchestration policy](../../.ai/workflow.yaml) и [task tracing](../../.ai/codex-task-tracing.md).

Остальные правила: (1) не поручать Codex поиск по GitHub, общие рассуждения, написание промптов и ревью, которые выполняются через чат; (2) не переносить в Codex широкий неопределённый research — сначала сузить задачу; (3) не раздавать одно изменение нескольким исполнителям одновременно без непересекающихся веток/границ; (4) передавать ссылку на Issue/PR, ожидаемый артефакт и критерий завершения; (5) результаты возвращать в GitHub, а не сохранять только в истории чата; (6) не утверждать измеренную стоимость агента, если её telemetry отсутствует.

Независимая задача не наследует историю соседнего чата или локального Codex: для неё координатор начинает отдельную сессию и передаёт GitHub handoff. Связную работу по тому же outcome можно продолжить в существующей сессии при полезном контексте; handoff сохраняет состояние, если нужен новый runtime или участник.

**Исторический пример (Issue #8, completed):** первым маршрутом предписывался исследовательский/управляющий чат с GitHub API для выявления доступных метрик и baseline; ограниченное локальное исполнение предусматривалось только при необходимости CLI. Это не текущее поручение.

## Эксплуатационный контроль семантических ошибок

Для случаев, когда успешный CI пропустил предметную ошибку, применять [Quality Escape Handling](quality-escape-protocol.md): зарегистрировать дефект, сопоставить Domain → OpenSpec → UI → Tests, получить детерминированный отрицательный regression case и усилить существующий PR gate. Первый принятый на рассмотрение пример — [UX-0 semantic quality escape](quality-escapes/ux-0-semantic-ui-2026-11-08.md) ([Issue #30](https://github.com/lehater/napms-2/issues/30), [Draft PR #31](https://github.com/lehater/napms-2/pull/31)). Проверка `semantic-contract` запускается в `Verify` автоматически на каждый PR; RCA и изменения Harness остаются под review. Новые типы ошибок требуют расширения контракта с подтверждённой семантикой.

## Методика минимального цикла

1. **Evidence:** зафиксировать реальную ошибку и её источник: PR/commit, поведение, результаты CI, отзыв пользователя.
2. **Root cause:** отделить подтверждённую причину от предположений, проверить действующие OpenSpec, тесты, AGENTS.md и Skills.
3. **Existing practice:** использовать готовые инженерные рекомендации и существующие проверки; не запускать собственные A/B моделей по умолчанию.
4. **Minimal prevention:** добавить конкретный регрессионный тест или уточнить существующие инструкции только при доказанном пробеле; не дублировать механизмы.
5. **Acceptance:** отдельный ограниченный PR, CI на финальном HEAD, независимое review и решение владельца. Допустим вывод «изменения не требуются».

## Modeling process improvement — Workbench iteration

The [retrospective](research/communication-set-workbench-retrospective.md) and [actor-goal-driven modeling research](research/actor-goal-driven-modeling.md) record the completed independent Communication Set Workbench modeling iteration (PR #203–211, with #205 remaining research), the improvement hypotheses and their evidence limits. The owner accepted the corresponding bounded changes to the existing Engineering Profile, artifact contracts and agent instructions on 2026-12-16 for the next-slice trial in [PR #212](https://github.com/lehater/napms-2/pull/212); the integrated accepted revision, rather than the research proposals themselves, governs the method.

Trial the owner-accepted changes in the next Domain-assisted Workbench modeling outcome as a reversible, evidence-informed method experiment, not remediation of a confirmed quality escape. Later upstream changes and repeated discussions motivate the trial; their preventability, root causes and potential effort reduction remain hypotheses. Selectively reconcile the relevant System Context as part of that outcome; handle remaining stale statuses and research dispositions separately; the [governance and Harness audit](research/governance-harness-audit.md) records the confirmed findings, proposed ownership refactor and evidence limits. Keep status reconciliation separate from instruction refactoring and any runtime/CI experiments. At the next meaningful slice boundary assess model adequacy and observed repeated approvals without new evidence, causes of material upstream changes, review finding types, repeated review/CI cycles, PR calendar duration and context-loss cases using existing GitHub evidence and available handoffs. Distinguish useful discovery from preventable rework, and calendar time from labor. Record the observed results, limitations and a decision to retain, adjust or revert the trial changes based on adequacy and process evidence, obtaining owner acceptance for consequential changes. Preserve useful iterative discovery; do not treat inconclusive observations as proof of improvement. No target counts, new telemetry, mandatory A/B runs, new gates or changes to Harness/CI are introduced; a known Draft gate outcome is not a content defect.

## Архитектурные границы

- Используем существующий стек: **OpenSpec → Codex CLI → GitHub PR → CI → review → merge**.
- Проверки кода (Ruff/Pyright/pytest/coverage), оценки агента (DeepEval-кандидат) и измерение SDLC решают **разные задачи**; не смешивать их в единую «оценку качества».
- Не внедрять отдельный демон улучшения Harness, новую платформу телеметрии, orchestration framework, dashboard, обязательный LLM-judge gate или A/B-прогоны моделей без отдельного обоснованного решения владельца.
- Не вводить произвольный порог coverage и не объявлять метрики агентных затрат, которые не собираются.
- Строго отделять экспериментальные ветки/сценарии от защищённого `main`; для изменений Harness необходим человек на review.
- Не копировать старый код или Harness из [NAPMS 1.0](https://github.com/lehater/napms).
- Проект публичный: исключить токены, секреты, пользовательские трассы с чувствительными данными.

## Инструкция для нового чата / агента

1. Открыть **актуальный GitHub `main`** и прочитать `AGENTS.md`, этот roadmap и связанные Issues. Не использовать историю чатов как источник истины.
2. Проверить открытые PR/Issues и явное поручение владельца; не выбирать автоматически старую исследовательскую задачу по исторической очереди.
3. Изучить актуальные `openspec/specs/` и CI; для новой продуктовой функциональности использовать штатный OpenSpec workflow. Для проблем качества — доказательный RCA по истории ошибок и доступным отраслевым практикам.
4. До делегирования выбрать маршрут из раздела «Маршрутизация задач и стоимость исполнения»; не передавать всё Codex CLI.
5. Работать в отдельной ветке, подготовить Draft PR с проверенным HEAD, CI, замечаниями и ограничениями. Merge — после ревью, зелёного CI и требуемой приёмки.

**Historical delivery context (November 2026):** [ConnectivityNeed (PR #47)](https://github.com/lehater/napms-2/pull/47) was the next slice at that checkpoint. Do not use this historical reference as current task admission or delivery priority; follow the current Product Roadmap, owner decisions and GitHub workflow. The next modeling-process trial is described above. No independent A/B runs are required.
