# Horizon AI Kit

Проектные правила и Skills для Horizon-Dream/Horizon-Core. Канонический комплект, адаптированный из Voidcrew AI Kit под утверждённые правила Horizon. См. [NOTICE](NOTICE.md) и [лицензию AGPL-3.0](LICENSE).

## Установка для GPT/Codex

В корне Horizon-Core (после принятия ветки подключения):
- Windows: запустить `INSTALL_AI_KIT.cmd`.
- Windows/Linux/macOS: `python install-ai-kit.py` (или `python3`).

Повторный запуск обновляет комплект. `python install-ai-kit.py --check` проверяет локальную установку без загрузки. Нужны Git и Python 3.11+. Подробности: [инструкция в Horizon-Core](https://github.com/horizon-dev-team/Horizon-Core/blob/setup/horizon-ai-kit/HORIZON-AI-KIT.md).

Если в вашей ветке ещё нет bootstrap-скрипта, выполните из корня игры:
```bash
git clone https://github.com/horizon-dev-team/Horizon-AI-Kit.git .horizon-ai-kit
python .horizon-ai-kit/install.py .
```
Обновление такого способа: `git -C .horizon-ai-kit pull --ff-only`, затем повторный запуск install.py. При отсутствии .gitignore добавьте локальные исключения для AGENTS.md, .agents/skills/, .horizon-ai-kit/, .horizon-ai-kit.json и docs/agent-kit/ (или переключитесь на ветку подключения).

Устанавливаются только проектные правила GPT/Codex: `AGENTS.md` и `.agents/skills/`, плюс локальные лицензионные уведомления. Не загружайте другие агентные интеграции. Конфликтующие локальные правки не перезаписываются. Не выполняет commit/push и не создаёт PR. Локальная установка не добавляет Skills в личный каталог ChatGPT.

| Skill | Назначение |
|---|---|
| horizon-traps | DM, TGUI, Rust, Multi-Z, орбиты, диагностика |
| feature-design-pipeline | От идеи до плана и реализации |
| player-abuse-review | Ревью эксплойтов и persistence |
| gear-rating | Анализ экипировки и предложений по балансу |
| npc-outfit | Сборка NPC из существующих ассетов |
| dmm-mapping | Только точечные правки, анализ, рендер и технические заглушки |

## Репозитории
- [Horizon-Core](https://github.com/horizon-dev-team/Horizon-Core): код и техническая архитектура.
- [Mind-Maps](https://github.com/horizon-dev-team/Mind-Maps): дорожная карта, задачи, геймдизайн.
- Horizon-AI-Kit: источник правил и Skills. Обновляйте их здесь, затем повторно запускайте установщик в Core.

Для маппинга установите SpacemanDMM отдельно, добавьте его в PATH или задайте DMM_TOOLS. Python-зависимости для анализа карт/спрайтов: `python -m pip install -r requirements.txt`. Проверяйте эвристики по актуальной ветке игры. Не создавайте полноценные карты. Не создавайте PR от имени агента.

## Проверка установщика

Запустите `python -m unittest discover -s tests` для smoke-теста без реального игрового checkout.
