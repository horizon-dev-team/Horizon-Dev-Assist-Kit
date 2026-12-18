# Horizon AI Kit

Проектные правила и Skills для Horizon-Dream/Horizon-Core. Канонический комплект, адаптированный из Voidcrew AI Kit под утверждённые правила Horizon. См. [NOTICE](NOTICE.md) и [лицензию AGPL-3.0](LICENSE).

## Установка в Horizon-Core (Windows/Linux)
```bash
git clone https://github.com/horizon-dev-team/Horizon-AI-Kit.git
python Horizon-AI-Kit/install.py /path/to/Horizon-Core
python Horizon-AI-Kit/install.py /path/to/Horizon-Core --check
```
Windows PowerShell: `./install.ps1 -Checkout C:\path\to\Horizon-Core`.
Python 3.11+. Установщик не скачивает зависимости, не запускает сборку, не делает commit/push и не создаёт PR. Не перезаписывает несогласованные локальные правки; при конфликте сначала сверьте изменения. Повторный запуск обновляет неизменённые управляемые файлы. Устаревшие файлы не удаляются автоматически. 

Codex: AGENTS.md и .agents/skills. Claude Code: CLAUDE.md и .claude/skills (указатели на канонические локальные Skills). Cursor: .cursor/rules/horizon.mdc. Другие агенты: загрузить AGENTS.md и нужный SKILL.md вручную, если автоматическое обнаружение не поддерживается.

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
