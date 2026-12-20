# Noyanlar Group · портал агента

Статический сайт (GitHub Pages) для агентов застройщика Noyanlar Group: Ocean Life, Sea Breeze, Four Seasons Life III, Olea Residence, La Palazzo, Solmaris, Sky Diora, The Blue Residence, Auralux и готовые квартиры с реальными фото. Подбор, калькулятор рассрочки 35% + 48 месяцев + 15% при ключах, расходы покупателя, КП в PDF (с логотипом Noyanlar или под брендом агентства), отправка в WhatsApp. Пять языков: русский, английский, турецкий, польский, немецкий.

- `data.js` собирается скриптом `build/build_data.py` из `build/data.tpl.js` (тексты проектов) и `build/units.json` (типы квартир и готовые квартиры, `build/make_units.py`).
- Прайс-листов у застройщика на диске нет: цены вносит менеджер в админке (`#/admin` → «Объекты»), их сразу видят все агенты. Если цены нет, агент вписывает её в калькулятор или в КП; без цены PDF и WhatsApp не собираются.
- `app.js` — интерфейс, `pdf.js` — КП на canvas, `style.css` — стили (публичная часть в фирменном стиле Noyanlar, кабинет агента с тёмной боковой панелью).
- `backend/` — сервер на Google Таблице и Apps Script (аккаунты агентов, КП, цены и статусы, админка). Инструкция: `backend/SETUP.md`.
- `tests/` — проверки на Playwright с локальной копией сервера (`tests/mock/server.js`).
