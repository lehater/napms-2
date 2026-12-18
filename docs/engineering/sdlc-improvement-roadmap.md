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

Каноническая политика выбора runtime, модели, reasoning mode, границы задачи/сессии и handoff — [workflow.yaml](../../.ai/workflow.yaml), `refinement.orchestration`. Применять её до делегирования; не отправлять задачи в Codex CLI по умолчанию. GitHub-only анализ, research и review выполнять в доступной способной среде; широкий неопределённый research сначала сузить. Детерминированные проверки остаются ответственностью существующих локальных инструментов и CI; существенные продуктовые/архитектурные решения и недоступные агенту проверки — ответственностью владельца.

Не раздавать одну правку нескольким исполнителям без непересекающихся границ; правила локальной работы и делегирования Codex — в [local execution guide](../../.ai/local-execution.md). Сохранять handoff и доказательства в существующем Issue/PR, а не только в истории чатов. Не утверждать измеренную стоимость агента без telemetry; для optional run correlation использовать [task tracing](../../.ai/codex-task-tracing.md).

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

The Domain-assisted Workbench modeling outcome in PR #216–221 exercised the owner-accepted method trial as a reversible, evidence-informed experiment. The trial does not establish remediation of a confirmed quality escape. Later upstream changes and repeated discussions motivate the trial; their preventability, root causes and potential effort reduction remain hypotheses. Selectively reconcile relevant System Context with each selected outcome; handle remaining stale statuses and research dispositions separately; the [governance and Harness audit](research/governance-harness-audit.md) records the confirmed findings, proposed ownership refactor and evidence limits. Keep status reconciliation separate from instruction refactoring and any runtime/CI experiments. At each meaningful slice boundary where process improvement is warranted, assess model adequacy and observed repeated approvals without new evidence, causes of material upstream changes, review finding types, repeated review/CI cycles, PR calendar duration and context-loss cases using existing GitHub evidence and available handoffs. Distinguish useful discovery from preventable rework, and calendar time from labor. Record the observed results, limitations and a decision to retain, adjust or revert the trial changes based on adequacy and process evidence, obtaining owner acceptance for consequential changes. Preserve useful iterative discovery; do not treat inconclusive observations as proof of improvement. No target counts, new telemetry, mandatory A/B runs or new gates are required; the original modeling trial left Harness/CI enforcement unchanged. A known Draft gate outcome is not a content defect.

**2026-12-18 observation and next trial:** [PR #221](https://github.com/lehater/napms-2/pull/221) was accepted and integrated after two substantive P1 and one P2 self-review findings were corrected; the [recorded owner exception](https://github.com/lehater/napms-2/pull/221#issuecomment-7796780784) substituted repeat self-review for independent review in that PR only. Its canonical documents retained draft/proposal markers and obsolete continuation instructions after integration. These are concrete status-reconciliation defects; the available evidence does not establish that the earlier modeling iterations or review work were preventable. Reconcile statuses separately and simplify the existing handoff policy to reuse canonical evidence and omit redundant routing metadata for ordinary continuation. Retain the current review and owner-acceptance requirements; the one-off exception does not justify a general relaxation. At the next selected product slice, use the existing loop above to compare observed stale statuses, repeated evidence/context reloads, avoidable rework and context-loss cases, review findings and adequacy. Use actual token/cost data only if already available and attributable. No additional reporting or telemetry required; the savings and causal effect remain unmeasured. Retain, adjust or revert the handoff change based on observed benefit and preserved quality.

## Архитектурные границы

- Используем существующий стек: **OpenSpec → Codex CLI → GitHub PR → CI → review → merge**.
- Проверки кода (Ruff/Pyright/pytest/coverage), оценки агента (DeepEval-кандидат) и измерение SDLC решают **разные задачи**; не смешивать их в единую «оценку качества».
- Не внедрять отдельный демон улучшения Harness, новую платформу телеметрии, orchestration framework, dashboard, обязательный LLM-judge gate или A/B-прогоны моделей без отдельного обоснованного решения владельца.
- Не вводить произвольный порог coverage и не объявлять метрики агентных затрат, которые не собираются.
- Строго отделять экспериментальные ветки/сценарии от защищённого `main`; для изменений Harness необходим человек на review.
- Не копировать старый код или Harness из [NAPMS 1.0](https://github.com/lehater/napms).
- Проект публичный: исключить токены, секреты, пользовательские трассы с чувствительными данными.

## Продолжение SDLC-работы в новом чате

Для явно заданной SDLC-задачи начать с актуального `main`, [AGENTS.md](../../AGENTS.md), этого roadmap и относящихся к задаче Issues/PR. Проверить явное поручение и принятые решения; историческая очередь не является текущим назначением. Для проблем качества следовать [Quality Escape Protocol](quality-escape-protocol.md); для фактических изменений спецификаций — установленным OpenSpec Skills. Выбор исполнителя, границы и handoff определяет workflow; проверки и интеграцию — [Quality Gates](quality-gates-baseline.md). Для изменений готовить Draft PR с результатами проверок, замечаниями и ограничениями на проверенном HEAD; соблюдать действующие условия перехода к Ready и интеграции. Сохранять человеческое review изменений Harness.

**Historical delivery context (November 2026):** [ConnectivityNeed (PR #47)](https://github.com/lehater/napms-2/pull/47) was the next slice at that checkpoint. Do not use this historical reference as current task admission or delivery priority; follow the current Product Roadmap, owner decisions and GitHub workflow. The modeling-process observations and next trial are described above. No independent A/B runs are required.
