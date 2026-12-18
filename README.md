# Toolshop QA — тестирование интернет-магазина

Учебный проект по тестированию веб-приложения
[Toolshop](https://practicesoftwaretesting.com): ручное тестирование,
проверка API и первые автотесты на Python.

## Что сделано
| Направление | Результат |
|---|---|
| Документация | Тест-план, чек-лист, отчёт о тестировании |
| Тест-кейсы | 31 тест-кейс ([таблица в Google Sheets](https://docs.google.com/spreadsheets/d/1c3UBFR_l5M7z7RRp47hlUmXEe3ZAgaOLs61fw_1KApg/edit?usp=sharing)) |
| Баги | 6 баг-репортов в [Issues](../../issues) |
| API | Коллекция Postman (11 запросов с проверками), 7 автотестов на pytest |
| UI | 8 автотестов на Playwright |

## Инструменты
Chrome DevTools, Postman, Python, pytest, requests, Playwright,
Git и GitHub, Google Sheets.

## Структура репозитория
- `docs/` — тест-план, чек-лист, тест-кейсы, баги, отчёт
- `postman/` — коллекция и окружение Postman
- `api_tests/` — автотесты API
- `ui_tests/` — автотесты интерфейса

## Как запустить автотесты (Windows, PowerShell)
1. Установи Python 3.11+ и Git.
2. Склонируй репозиторий и перейди в папку:
   `git clone https://github.com/Blessed011/toolshop-qa.git`, затем `cd toolshop-qa`
3. Создай и включи окружение: `python -m venv .venv`, затем
   `.venv\Scripts\Activate.ps1`
4. Установи библиотеки: `pip install -r requirements.txt`
5. Установи браузеры: `playwright install chromium`
6. Запусти API-тесты: `python -m pytest api_tests`
7. Запусти UI-тесты: `python -m pytest ui_tests --headed`


## Автор
Александр Саргсян, asgeminibless@gmail.com