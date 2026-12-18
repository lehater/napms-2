# SDLC-01 — Python Quality Gates: baseline и правила

**Issue:** [#7](https://github.com/lehater/napms-2/issues/7).
**Дата измерения:** 2026-11-07 (запуск GitHub Actions от 2026-11-06 22:56 UTC).
**Источник:** `main` на момент ответвления — `195391e86b0b8d0b9e0a752e71f6aceab3bb306c`;
измерительный commit — `c53f1a3e6bdeaf54b98f568264c241f3f9ed7f7c`;
[Verify run #22](https://github.com/lehater/napms-2/actions/runs/42308341688).
**Подтверждение gate policy:** [Verify run #23](https://github.com/lehater/napms-2/actions/runs/42308615660) — оба jobs PASS, Ruff core 0 замечаний; три advisory шага имеют исходный outcome `failure` в job summary, без блокировки CI.
**Область:** `src/`, `tests/`, 60 существующих pytest-тестов; исходный код и контракты продукта не изменены.

## 1. Воспроизводимое выполнение

Python 3.12 (в исходном CI — 3.12.16), Linux runner; зависимости устанавливаются в виртуальную среду. Для Pyright нужен Node.js, используемый Python-обёрткой Pyright; отдельный проектный Node-пакет не создаётся.

```bash
python -m pip install -e '.[test,quality]'
python -m pytest -q --cov=napms --cov-report=term-missing
python -m ruff check --select E4,E7,E9,F src tests
python -m ruff check src tests
python -m ruff format --check src tests
python -m pyright
```

GitHub `Verify` выполняет те же команды в job `application` и отдельно проверяет `openspec validate --all --strict` в `validate`. Локально каждый инструмент возвращает ненулевой код при нарушениях. В CI **только расширенный Ruff, форматирование и Pyright** имеют `continue-on-error`, их исходные outcomes показаны в summary и логах. Инструменты измерения закреплены через extra `quality`: Ruff **0.17.4**, Pyright **1.1.414**, pytest-cov **7.1.0**. Pyright: Python 3.12, `basic`, `src/` и `tests/`; Ruff: Python 3.12.

## 2. Измеренный baseline

| Проверка | Результат измерения | Режим |
|---|---|---|
| pytest и HTTP/AC-01…AC-08 | **60 passed**, 1 существующее deprecation warning | blocking |
| OpenSpec | **PASS** | blocking |
| Ruff core `--select E4,E7,E9,F` | **0 диагностик**, PASS на run #23 | blocking |
| Coverage (`napms`, statements) | **324 / 341**, **95%** округлённо | измерение; порога нет |
| Ruff расширенный `check src tests` | **19 диагностик**, exit 1 | advisory |
| Ruff `format --check` | **10 из 11** Python-файлов требуют форматирования, exit 1 | advisory |
| Pyright `basic` | **8 errors**, 0 warnings, exit 1 | advisory |

Детализация покрытия: `dev.py` — **51/68, 75%**; `domain.py` — 19/19; `http.py` — 127/127; `storage.py` — 40/40; `use_cases.py` — 87/87; `__init__.py` — 0 инструкций. Подпроцессы, запускаемые интеграционными тестами, не собираются обычным `pytest-cov` автоматически; показатель отражает измеренные процессы и ветки, а не гарантию полной проверки CLI или безопасности.

Распределение 19 Ruff-диагностик: `C408` — 7, `I001` — 4, `PLW1510` — 3, `SIM117` — 3, `C401` — 1, `UP017` — 1. Ошибки Pyright находятся в `src/napms/http.py`: `reportInvalidTypeForm` — 5, `reportArgumentType` — 3. В частности, проверяющий выявляет динамические аннотации и недостаточно точные типы при построении ответа. Не следует исправлять их массовыми `ignore` или `Any` без проверки API-контрактов.

## 3. Gate policy

- **Сразу blocking:** существующие 60 тестов, OpenSpec и минимальный Ruff `--select E4,E7,E9,F` (синтаксические/критичные ошибки и неопределённые имена). На run #23 выбранный набор проходит с 0 диагностик.
- **Advisory:** расширенный Ruff, полный Ruff format, Pyright. Сейчас их массовое включение в обязательный gate сломало бы `main` на уже существующих нарушениях. Каждое последующее изменение должно анализировать новые диагностические сообщения.
- **Coverage:** фиксируем покрытие по модулю и общее число; не вводим `--cov-fail-under` без оценки риска конкретных непройденных сценариев. Следующая итерация может добавить subprocess coverage, если это влияет на решения.
- **Повышение строгости:** сначала отдельный небольшой PR исправляет конкретный класс существующих замечаний; при подтверждённом нулевом baseline и зелёном CI правило переводится в blocking. Реформатирование всех файлов и аннотация всей кодовой базы — отдельные изменения, не часть этого измерения.
- **Версии:** инструменты измерения закреплены точно; runtime-зависимости проекта пока заданы диапазонами, что оставляет дрейф транзитивных версий между запусками. В долгоживущем сравнении следует сохранять перечень фактически установленных версий или закреплять environment snapshot.

## 4. Минимальная security-оценка

В текущем `Verify` уже существуют негативные HTTP/security-тесты и OpenSpec-ограничения dev/test boundary; Ruff-core обнаруживает отдельные статические ошибки, но **не является SAST**. Постоянный dependency-audit не добавлен: runtime/транзитивные версии пока не lock-фиксированы, а результаты внешней базы уязвимостей меняются во времени. Кандидат для следующего изолированного эксперимента — `pip-audit` на сохранённом resolved dependency snapshot с датой и URL advisory, сначала informational. Вводить новый blocking security gate можно после проверки сигнала и false positives.

## 5. Границы результата

Это baseline **качества продукта**, а не доказательство эффективности Codex/Harness. CI не записывает внутренние решения агента, его токены и стоимость. Метрики процесса `PR → CI → merge` — отдельная задача [#8](https://github.com/lehater/napms-2/issues/8). Результат не служит разрешением эксплуатации NAPMS вне локального dev/test.

## 6. Локальные проверки

Ограниченный пилот PolicyRule из [Issue #57](https://github.com/lehater/napms-2/issues/57) заменён общими локальными профилями из §7. Скрипт `scripts/check-fast.py` теперь выбирает Python, Web, смешанный, документационный или полный набор. Ранее зафиксированные замеры SDLC-01 в §1–5 остаются историческим baseline.

## 7. Staged verification (Issue #57)

**Workflow:** `.github/workflows/verify.yml` keeps the existing required contexts `validate`, `semantic-contract`, `application`, and `web`.

| Stage | Checks | Integration status |
| --- | --- | --- |
| Local iterations | `python3 scripts/check-fast.py`: Python Ruff core and changed test files, Web build/semantic check, OpenSpec on spec changes, or FULL for unknown/dependency/CI scope | Development feedback only |
| Draft PR (known non-docs-only cumulative diff) | Python compile + Ruff core; Web build/typecheck only when `web/` changed; OpenSpec and semantic-contract | Required application/web deliberately fail with clear **EXPECTED Draft FAST** summary, so FAST cannot be mistaken for FULL |
| Ready PR and subsequent synchronize (non-docs-only) | FULL backend/coverage, Ruff core, Web build and real-backend Playwright, OpenSpec + semantic-contract on pull-request merge candidate | Required product checks PASS only after FULL |
| Unknown/unsafe PR scope | FULL even in Draft | Draft required contexts remain blocked |
| Documentation or allowlisted Harness policy PR | Existing strict documentation allowlist plus modified existing regular UTF-8 `.ai/workflow.yaml`, `decompose/SKILL.md` and `execute-task/SKILL.md` in `.agents/skills/`; app/web skipped | validate (including workflow YAML structure) + semantic-contract still run |
| Manual dispatch | FULL | Explicit regression run available; no automatic post-merge push run (removed in PR #96) |

The classifier uses the **cumulative PR diff** (merge candidate against current base), not just the last commit. For known non-docs-only changes, Draft `synchronize` stays FAST and `ready_for_review` triggers FULL on the same HEAD; unknown/unsafe changes use FULL. Draft application/web jobs intentionally finish non-green when they run, so FAST cannot be mistaken for FULL. The legacy `docs-only` classification covers documentation and the narrow Harness text allowlist; these PRs intentionally skip application/web in both Draft and Ready; the additive `ci-required` aggregate rejects Draft even for docs-only changes and evaluates applicable checks for Ready. GitHub may count a skipped required job as successful. Keep these distinctions when interpreting CI; a Draft PR cannot merge, and a skipped job does not establish that FULL ran.

The historical PR #61 rationale was based on `strict_required_status_checks_policy=false`. The live [Ruleset #26658822](https://github.com/lehater/napms-2/rules/26658822) was read on 2026-12-16: active, strict=true, required contexts remain validate, semantic-contract, application and web; squash PR integration is required, and ci-required is additive, not a required context. Before merge, recheck live rules, freshness against current main and final candidate evidence; if the base changes, update the branch and rerun applicable checks. PR #96 removed the automatic post-merge push run when enabling pre-merge verification. Keep manual FULL, Draft fail-closed behavior and required contexts. Strict freshness alone does not demonstrate that further integration checks are redundant. Product test coverage and required contexts remain unchanged for product changes; failed classification takes the FULL path.

### Local usage

```bash
python3 scripts/check-fast.py --dry-run  # show affected areas and selected commands
python3 scripts/check-fast.py            # run the selected local checks
python3 scripts/check-fast.py --full     # optional full local regression for diagnosis
```

Local FAST intentionally avoids the full pytest and Playwright suites; the final Ready non-docs-only PR performs both in GitHub. The explicit allowlist in scripts/ci_test_selector.py controls the non-product CI exception. Mixed changes retain applicable product checks; unlisted Harness files, additions, deletions, renames and unsafe file modes fall back conservatively. Local changes confined to the same documentation and Harness allowlist use documentation whitespace checks (and OpenSpec strict for spec changes) after verifying Harness base, index and working-tree files as regular non-executable UTF-8 text. Mixed product/Harness changes remain FULL locally; final CI still validates workflow YAML and semantic contracts. If a test file under `tests/` changed, its specific pytest file is run locally. Renames, deletions, unknown paths, dependency and CI configuration changes, and unavailable diff classification fall back to FULL. Full regression remains available explicitly.

## 8. Verification and handoff

Applies to implementation and documentation work, whether or not a prepared Issue is used.

- For local Python/Web iterations, prefer targeted checks and `make check` for FAST feedback. Reserve `make check-full` for integration/diagnosis; follow the existing classifier and final CI policy in §7. For docs-only changes, run `git diff --check` and applicable OpenSpec checks. If local execution is unavailable, state which checks are NOT RUN.
- Before handing off OpenSpec changes for review, run `openspec validate --all --strict` on the final files when the CLI is available. If unavailable, disclose the missing local check and use the exact PR's `Verify / validate` result. Never claim a check that was not run.
- For implementation handoff, identify exact PR head SHA, matching CI run and attempt, blocking/advisory outcomes, applicable OpenSpec task status and outstanding limitations. Include a reproducible user smoke scenario when applicable. For REAL UI, apply the separate [conformance contract](../ux/real-ui-conformance.md), including per-screen shared component reuse evidence and actual desktop render review. If a browser is unavailable, report UI review PENDING and request the existing owner review; never claim visual conformance from CI or an unreviewed screenshot.
- Use the [GitHub CI evidence and waiting procedure](../../.ai/github-operations.md#ci-evidence-and-bounded-waiting) when reading or waiting for checks. Recheck final-head CI after substantive fixes and applicable freshness before merge; keep review, owner acceptance and CI distinct. Record owner acceptance in the PR before squash merge. Do not weaken existing gates.
