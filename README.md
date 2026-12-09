# ExTellect Daily AI Digest

Веб-приложение для ежедневной генерации AI-дайджеста: **FastAPI + Next.js + CrewAI**, LLM и изображения через **ProxyAPI**, БД **SQLite** (путь задаётся `DATABASE_URL`).

## Контрольные точки

| Точка | Дата | Что изменилось |
|-------|------|----------------|
| **А** | 19.08.2026 | Пакет **«практичный дайджест»**: поиск и отбор материалов с прикладной пользой (обзоры, сравнения, кейсы), а не только новости о релизах моделей. |
| **Б** | 20.08.2026 | **Объединение стилей:** «Серьёзный» и «Курьёзный» сливаются в один режим **«Дайджест ИИ»** — смешанный пул без выбора типа на шаге 0. |

**Как пользоваться метками в переписке**

- **«До точки А»** — до пакета «практичный дайджест» (19.08.2026): другой баланс источников, фильтров и подсказок на шаге 1.
- **«Точка А» / «как на А»** — после практичного пакета, но **ещё два типа** на шаге 0 (Серьёзный / Курьёзный).
- **«Между А и Б»** — точечные фиксы после А (Telegram, ручные URL, заголовки, UTM); тип выпуска на шаге 0 не менялся.
- **«Точка Б» / «после точки Б»** — один «Дайджест ИИ», объединённый сбор serious + curious на шаге 1.

### Точка А (19.08.2026) — что изменилось

Зафиксированный набор правок под **практичный выпуск**: в дайджесте должны чаще попадать материалы «как применить ИИ в работе, учёбе и быту», а не только сухие новости о моделях и релизах.

**Поиск и источники**

- В `source_tiers.txt` добавлены и усилены прикладные площадки (`lifehacker.ru`, `rb.ru`, `cnews.ru`) — в tier-списки и seed-URL.
- В `digest_service.py` — отдельный rescue-запрос `_step1_practical_tools_query` в цепочке добора для серьёзного выпуска (если обычная выдача «сухая» или старая).

**Фильтры и ранжирование**

- В `step1_candidate_policy.py` — сигнал `has_practical_review_signal`: качественные обзоры и сравнения не отсекаются как `product_tool_promo`, если это не лендинг и не чистая реклама.
- В `digest_contract.txt` — приоритет практической пользы при равной новостной значимости.

**Документация и интерфейс**

- Маркер **точки А** в README; описание практичного уклона шага 1.
- Подсказки в `DigestWizard.tsx`: на шагах 1–2 — про прикладные обзоры и ручные ссылки; на шаге 3 — как оценивать практичность через блоки «Польза» и «Аудитория».

**Что при этом не менялось**

- На шаге 0 по-прежнему **два типа** выпуска про ИИ: **Серьёзный** и **Курьёзный** (раздельный поиск и фильтры).
- Тема «Стиль», шаги 2–4, общая схема мастера — без изменений.

### Между А и Б (19–20.08.2026)

Доработки поверх точки А; выбор Серьёзный/Курьёзный на шаге 0 **сохранялся**:

- Telegram: прямой парсинг `t.me/s/…` вместе с ProxyAPI (ссылки из каналов, в т.ч. Технократия).
- Шаг 2: блок ручных URL под пулом; сохранение выбора при добавлении ссылки.
- Шаг 3: заголовок новости перед «Суть новости».
- Пул: восстановление обрезанных заголовков; очистка URL от UTM/query.

### Точка Б (20.08.2026) — объединение серьёзного и курьёзного стилей

**Суть:** редактор больше не выбирает «деловой» или «курьёзный» выпуск. Один режим **«Дайджест ИИ»** сам собирает **смешанный** пул: деловые новости, практичные обзоры и умеренно развлекательные истории про ИИ.

| | После точки А | После точки Б |
|---|---------------|---------------|
| Шаг 0 | Серьёзный / Курьёзный / По умолчанию | Одна кнопка «Сохранить параметры шага 0», подпись «Дайджест ИИ» |
| Поиск | Два контура: tier для serious, `curious_source_hosts` для curious | Один контур: tier для всех + **автодобор** курьёзных и практичных источников |
| Фильтры | Профиль `curious` с `off_topic_not_curious` | Для новых выпусков — профиль `serious` |
| Финал (новые выпуски) | Заголовок/лид от выбранного типа | «Пять новостей про ИИ», смешанный лид |

**Технически**

- `digest_type_policy.py`: legacy `curious` нормализуется в `serious`; отдельный курьёзный контур шага 1 отключён.
- Шаг 1: `serious_tier` + добор (`serious_use_curious_tiers`, rescue: practical → curious → fresh tier-1).
- Старые выпуски с `digest_type=curious` в БД: финал шага 4 может остаться курьёзным; новый сбор шага 1 — уже по объединённым правилам.
- Плашки «Серьёз / Курьёз» на карточках — угол **материала**, не режим выпуска.

**Обновлено вместе с объединением:** UI мастера и памятки, `step1_search_routing.py`, rescue в `digest_service.py`, заголовки в `platform_assembly.py`, README, `STEP1_PIPELINE.md`, `AGENTS.md`, целевые тесты.

## Структура проекта

```text
main.py                      # запуск backend + frontend одной командой
run-docker.bat, stop-docker.bat
push_to_github.bat, push_dockerhub.bat
docker-compose.yml
backend/
  app/
    api/
      routes_digests.py      # REST API выпусков (шаги 0–4)
      routes_config.py       # GET /config — сводка настроек для UI
      routes_source_tiers.py # редактор доменов источников (tier-1/2/3)
    config.py                # Settings: .env + pipeline_settings.json
    crew/agents.py, workflow.py, model_policy.py
    services/
      digest_service.py      # пайплайн шагов 0→4, HTTP-верификация ссылок
      news_search.py         # tier-поиск, ProxyAPI / SerpAPI / Tavily
      source_tiers_editor.py # seed-URL и tier-домены для шага 1
      step1_url_registry.py  # реестр raw/verified/reject URL между прогонами
      step1_web_search_cache.py
      step1_statistics.py, step1_statistics_insights.py
      step1_filters.py, step1_filter_settings.py, step1_filter_audit.py
      step1_curious_yield.py, curious_tone.py
      step1_search_routing.py, digest_type_policy.py, digest_defaults.py
      step1_phase_timers.py, step1_usage_breakdown.py, step1_web_search_stats.py
      step1_tiers_autoblock.py, step1_cancellation.py, step1_live_progress.py
      article_reader_fallback.py, telegram_channel_monitor.py
      platform_assembly.py, reader_copy.py, export_service.py
      usage_cost.py, cost_tracker.py, digest_pool_stats.py, digest_list.py
    pipeline_settings.json       # батчи, таймауты, telegram, лимиты ₽, логи
    step1_filter_settings.json   # порог воронки, порядок фильтров (единый «Дайджест ИИ» = serious)
    digest_defaults.json         # дефолты шага 0
    prompts/digest_contract.txt, source_tiers.txt, curious_source_hosts.txt
    proxyapi_client.py, models.py, schemas.py, database.py
  tests/                     # pytest (461 тест)
  storage/                   # SQLite, docx, JSON (Docker: volume на хост)
  logs/
  .env.example
frontend/
  app/page.tsx               # панель выпусков
  app/digests/[id]/page.tsx  # мастер 0→4
  components/Dashboard.tsx, DigestWizard.tsx
  lib/api.ts
docs/                        # runbook и дорожки шага 1 (см. ниже)
AGENTS.md                    # подсказки для агентов Cursor
```

## Пайплайн шагов 0 → 1 → 2 → 3 → 4

Мастер — одна страница `/digests/{id}`; блоки идут сверху вниз. Статус в шапке совпадает с полем `status` в API.

| Шаг | Статус после успеха | Пользователь | Сервер |
|-----|---------------------|--------------|--------|
| 0 | `step_0` | Окно дат + режим «Дайджест ИИ» | Сохраняет параметры; канонический тип — **serious** (`digest_defaults.json`); legacy `curious` нормализуется |
| 1 | `step_1_candidates` | «Запустить сбор», опционально URL в поле, пересборка пула | Tier-поиск, HTTP-верификация, фильтры, пул кандидатов (мин. **10** verified) |
| 2 | `selected` | Выбор 5 → «Подтвердить 5»; порядок drag-and-drop или «Оптимально по мнению ИИ» → «Применить порядок» | Пятёрка и порядок; при смене состава/порядка сбрасываются шаги 3–4 |
| 3 | `analytics_ready` | Автозапуск после порядка или «Запустить аналитику вручную» | AnalyticsAgent: карточки по новостям + хэштеги |
| 4 | `final_ready` | Тексты площадок, копирование, «Зафиксировать выпуск» | ReaderCopyAgent + `platform_assembly.py`; тексты Telegram / MAX / VK / Дзен |

### Шаг 0

- Дефолты: **3 рабочих дня**, единый режим **«Дайджест ИИ»** (`backend/app/digest_defaults.json`).
- Новый выпуск на сегодня (`POST /digests/create`) сразу проходит шаг 0 с этими дефолтами.
- Окно дат можно менять через `PATCH …/news-window` без сброса шага 0.
- Для режима ИИ в шаге 0 есть ползунок **«Баланс серьёзный ↔ курьёзный»** (1–10) — сохраняет
  `step1_serious_curious_extra_batches` для следующего запуска шага 1.

### Шаг 1

- При `web.enable_fetch: true` — ProxyAPI web_search по tier-политике, seed-ленты, Telegram-монитор, реестр URL, Crew fallback при нехватке verified.
- Поиск ориентирован на практичность: в приоритете материалы с прикладной пользой (обзоры, сравнения и сценарии применения ИИ в работе/учёбе/быту), а не только релизы моделей.
- **Ручные URL** в поле шага 1 — обязательные материалы: не режутся лимитом «3 с домена» в пуле; при пересборке подтягиваются из сохранённого выпуска, если поле пустое.
- **Лимиты домена:** в пуле шага 1 — до **3** статей с одного сайта; в топ‑5 на шаге 2 — не более **2** с одного сайта.
- Остановка сбора: `POST …/step1/cancel`; прогресс: `GET …/step1/progress`.
- Статистика воронки и расходов: кнопка «Статистика шага 1» → `GET …/step1/statistics`.
- Пересборка: `POST …/step1/run` с `"rebuild": true`; частичная — с `keep_candidate_ids`.

Документация: [docs/STEP1_PIPELINE.md](docs/STEP1_PIPELINE.md), [docs/STEP1_SEARCH_FLOWCHART.md](docs/STEP1_SEARCH_FLOWCHART.md), [docs/STEP1_LINKS_RUNBOOK.md](docs/STEP1_LINKS_RUNBOOK.md).

### Шаг 2

- «Подтвердить 5» / «Оставь топ‑5» — только сохранение состава (`POST …/step2/select`).
- «Оптимально по мнению ИИ» — порядок через ProxyAPI, **не** запускает шаг 3.
- Шаг 3 стартует после **«Применить порядок»** при `auto_run_step3_after_order: true` в `pipeline_settings.json`.
- Ручной URL на шаге 2: `POST …/step2/manual-url`.

### Шаг 3

- `POST …/step3/confirm-ready` — аналитика по выбранной пятёрке.

### Шаг 4

- Последовательность в UI: `generate-images` (если включено) → `select-image` → `generate-texts`.
- Тексты под заголовком — **2–4 предложения**, до **450 символов** (без заголовка); `reader_copy.py`, `ReaderCopyAgent`.
- **Заголовки новостей** в финальных текстах — полные: при сборке шага 4 подтягиваются со страницы, если в базе сохранён укороченный вариант.
- Кнопки копирования:
  - Telegram: **две отдельные кнопки** — «анонс к картинке» и «основной пост (5 новостей)».
  - MAX/Дzen: копируйте только через кнопку (HTML-формат).
  - VK: plain text кнопкой.
- Во время `generate-texts` доступна остановка: **«Принудительно остановить генерацию»**.
- «Зафиксировать» — `POST …/finalize` (учёт стоимости выпуска).
- Legacy: `POST …/step4/confirm-final` — тексты + обложка одним вызовом.

### Публикация на площадках

Сборка — `platform_assembly.py` (не копируйте сырой markdown из textarea для MAX/Дzen, если нужно форматирование):

| Площадка | Формат | Публикация |
|----------|--------|------------|
| Telegram | Markdown (2 части) | 1) «Скопировать анонс для Telegram (к картинке)» → подпись к медиа; 2) «Скопировать пост Telegram (5 новостей)» → отдельным сообщением |
| MAX | HTML (`<b>`, `<a>`, `<br>`) | Только кнопка копирования → веб-редактор MAX |
| Дзен | HTML (разделитель «—») | Только кнопка копирования |
| ВКонтакте | Plain text, CAPS, URL в «Подробности:» | «Скопировать для VK»; между новостями `· · ·` |

Подпись ExTellect: канал MAX — [max.ru/channel_extellect](https://max.ru/channel_extellect).

**Обложка** не входит в буфер с текстом: JPG в `images/` или скачивание варианта на шаге 4 при `enable_image_generation: true`. Экспорт `.docx` — архив и сверка.

При открытии выпуска тексты MAX/Дzen в устаревшем markdown пересобираются в HTML автоматически.

## API endpoints

Базовый префикс выпусков: `/digests`. Конфигурация: `/config`, `/config/source-tiers`.

**Выпуски**

- `POST /digests/create` — создать или открыть выпуск на сегодня
- `GET /digests` — список
- `GET /digests/{id}` — состояние мастера
- `POST /digests/{id}/finalize` — зафиксировать выпуск

**Шаг 0:** `POST …/step0`, `PATCH …/news-window`

**Шаг 1:** `POST …/step1/run`, `POST …/step1/cancel`, `GET …/step1/progress`, `GET|PUT …/step1/filters`, `GET …/step1/statistics`, `POST …/step1/discovered/{news_id}/feedback`, `GET /digests/step1/manual-ratings/export`

**Шаг 2:** `POST …/step2/select`, `POST …/step2/manual-url`, `POST …/step2/order`, `POST …/step2/order/ai-optimal`

**Шаг 3:** `POST …/step3/confirm-ready`

**Шаг 4:** `POST …/step4/generate-images`, `…/select-image`, `…/generate-texts`, `…/generate-texts/cancel`, `…/confirm-final`

**Артефакты:** `GET …/final`, `GET …/docx`, `GET …/image?variant=N`

**Служебный:** `GET /health` → `{"status":"ok"}`

## Конфигурация

### `backend/.env`

Шаблон: [backend/.env.example](backend/.env.example). Минимум:

```env
PROXYAPI_API_KEY=ваш_ключ
```

LLM, web_search и изображения идут на единый API ProxyAPI: **`https://api.proxyapi.ru/v1`** (дефолт в `backend/app/config.py`). Явно задавать `PROXYAPI_BASE_URL` обычно не нужно; если переменная есть, приложение приводит её к этому адресу.

VPN для ProxyAPI **не нужен** (сборка пула на шаге 1 и тексты на шаге 4). VPN может лишь помочь открывать отдельные зарубежные новостные сайты с вашего ПК; на работу ключа API это не влияет. Документация: [proxyapi.ru/docs](https://proxyapi.ru/docs).

Модели агентов и чата — **`openai/gpt-4.1-mini`** (`backend/app/crew/model_policy.py`). Модель `gpt-4.1-nano` в каталоге ProxyAPI отсутствует.

Порты, `DATABASE_URL`, лимиты шага 1 и флаги можно переопределить переменными окружения; иначе читаются из [backend/app/pipeline_settings.json](backend/app/pipeline_settings.json).

Опционально: `SERPAPI_API_KEY`, `TAVILY_API_KEY` — альтернативный поиск (`web_search_prefer_alt_providers: false` по умолчанию).

### JSON в репозитории

| Файл | Назначение |
|------|------------|
| [pipeline_settings.json](backend/app/pipeline_settings.json) | web_fetch, батчи и timebox шага 1, Telegram, лимиты ₽, crew enrich, curious_yield, автозапуск шага 3, обложки, логи |
| [step1_filter_settings.json](backend/app/step1_filter_settings.json) | фильтры, `min_discovered_pages`, `min_collection_iterations` (serious: **3**) |
| [digest_defaults.json](backend/app/digest_defaults.json) | дефолты шага 0: serious, 3 рабочих дня |

### Параметры шага 1 (актуальные значения в pipeline_settings.json)

| Параметр | Значение | Назначение |
|----------|----------|------------|
| `batch_size` | 14 | URL в tier-батче |
| `search_fetch_limit` | 64 | сырые URL за collect |
| `urls_checked_per_collect` | 48 | HTTP-проверок за проход |
| `soft_time_limit_sec` | 480 | мягкий таймаут цикла |
| `hard_time_limit_sec` | 600 | жёсткий таймаут |
| `tier_max_web_search_batches` | 8 | батчей ProxyAPI за tier-проход |
| `max_cost_rub` | 50 | бюджет ProxyAPI на шаг 1 |
| `max_candidates_for_ui` | 25 | верхняя граница пула в UI |
| `first_offer_min_candidates` | 20 | минимальный размер первого предложения пула (добор без пересборки) |
| `serious_curious_extra_batches` | 0–10 | усиление курьёзного добора в unified режиме (ползунок шага 0) |
| `verify_workers` | 8 | параллельные HTTP-проверки |
| `crew_fallback_only_if_empty` | true | Crew только если verified = 0 |
| `crew_enrich_verified_scores` | true | доп. скоринг ScoringAgent по verified |
| `tier_strict_search` | true | поиск по доменам политики |
| `telegram_monitor_enabled` | true | монитор каналов в seed |
| `telegram_via_proxyapi` | true | ленты каналов через ProxyAPI web_search |
| `telegram_direct_fallback` | false | прямой HTTP к t.me не дублируется |
| `telegram_proxyapi_context_size` | medium | контекст web_search по Telegram |
| `cheap_sources_first` | true | сначала seed-ленты (приоритет `.ru`), резерв времени под web_search |

Минимум успешного пула: **10** verified (`STEP1_MIN_VERIFIED` в коде).

## Запуск

### Локально

```bash
python main.py
```

Флаги: `--no-install`, `--backend-only`, `--frontend-only`, `--reload`, `--clean-frontend`, `--force`, `--backend-port`, `--frontend-port`.

1. `backend/.env` с `PROXYAPI_API_KEY`
2. `frontend/.env.local`: `NEXT_PUBLIC_API_BASE=http://127.0.0.1:8000`
3. [http://localhost:3000](http://localhost:3000) → «Создать или открыть сегодняшний дайджест»

Проверка: `GET http://127.0.0.1:8000/health` (заголовок `X-Request-ID` на ответах API).

### Docker

`docker compose up --build` или `run-docker.bat`. UI :3000, API :8000.

Данные на хосте:

- `backend/storage/` — SQLite `storage/digest.db`, docx, JSON, реестр URL
- `backend/logs/` — `app-YYYY-MM-DD.log`, `step1-curious-tone-*.log`

Локальный запуск без Docker по умолчанию использует `sqlite:///./digest.db` в каталоге backend (зависит от cwd).

### Docker Hub

`push_dockerhub.bat` / `scripts/push_to_dockerhub.py`, CI: `.github/workflows/docker-publish.yml`. Подробнее: [docs/DOCKERHUB_SETUP.md](docs/DOCKERHUB_SETUP.md).

## Тестирование

```bash
cd backend && python -m pytest tests -q
```

Регрессия шага 1:

```bash
cd backend && python -m pytest tests/test_step1_link_validation_smoke.py tests/test_step1_regression_pipeline.py tests/test_step1_filters_config.py tests/test_step1_statistics.py tests/test_digest_pipeline_chain.py -q
```

Сквозной офлайн 0→4 (моки): `tests/test_digest_pipeline_chain.py`.

Frontend: `cd frontend && npm run build`.

Browser E2E: `python main.py` → мастер 0→4 на `/digests/{id}`; шаг 1 — длительный запрос; шаг 4 — Telegram: отдельно анонс (подпись к картинке) и основной пост; MAX/Дzen — HTML кнопками; обложка отдельно.

См. [AGENTS.md](AGENTS.md).

## AI-агенты (CrewAI)

NewsResearchAgent, SourceVerificationAgent, ScoringAgent, OrderingAgent, AnalyticsAgent, ReaderCopyAgent, PlatformWriterAgent, ImagePromptAgent, QualityControlAgent.

Модели и тарифы — через ProxyAPI (`https://api.proxyapi.ru/v1`, OpenAI-совместимый клиент и CrewAI/LiteLLM). Для агентов используется **`gpt-4.1-mini`**; учёт в `llm_cost_records` и `usage_cost.py`.

## Логирование

Консоль и `backend/logs/app-YYYY-MM-DD.log`. HTTP middleware с `X-Request-ID`. Модули: `app.digest`, `app.proxyapi`, `app.http`, `app.step1.curious_tone`.

## Документация

| Документ | Тема |
|----------|------|
| [AGENTS.md](AGENTS.md) | подсказки для Cursor-агентов |
| [docs/CURSOR_MODELS.md](docs/CURSOR_MODELS.md) | выбор моделей в IDE |
| [docs/STEP1_PIPELINE.md](docs/STEP1_PIPELINE.md) | дорожка шага 1 |
| [docs/STEP1_SEARCH_FLOWCHART.md](docs/STEP1_SEARCH_FLOWCHART.md) | блок-схема поиска |
| [docs/STEP1_LINKS_RUNBOOK.md](docs/STEP1_LINKS_RUNBOOK.md) | битые ссылки, серые плашки |
| [docs/STEP1_OPTIMIZATION_BASELINE.md](docs/STEP1_OPTIMIZATION_BASELINE.md) | метрики шага 1 |
| [docs/STEP1_COST_OPTIMIZATION_STEPS.md](docs/STEP1_COST_OPTIMIZATION_STEPS.md) | оптимизация стоимости |

## GitHub и порты

`push_to_github.bat "сообщение"` — см. `docs/push_protocol.log`.

Если порт занят: `python main.py --reload` для разработки; согласуйте `BACKEND_PORT`, `FRONTEND_PORT`, `NEXT_PUBLIC_API_BASE`.

## Примечания

- При `web.enable_fetch: false` для шага 1 нужны ручные URL (5–10) в `step1/run`.
- Обложки: `enable_image_generation: false` — готовые JPG в `images/`.
- В топ‑5 — только кандидаты с «Читаемый заголовок», «Ссылка рабочая», «Можно в топ‑5».
- Редактор источников (tier-домены) — в UI мастера / API `GET|PUT /config/source-tiers`.
- Если шаг 1 «не добирает» пул при живом ProxyAPI — смотрите доступ к новостным сайтам и лог `cheap_seed…reserve` / `responses.web_search`; VPN для API не требуется.
