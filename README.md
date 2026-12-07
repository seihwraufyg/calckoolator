# Wolfram|Alpha — исследовательское тестирование

Учебный QA-проект: исследование публичного веб-интерфейса Wolfram|Alpha, сценариев Wolfram ID и Full Results API.

## Состав проекта
- `WolframAlpha_Исследовательское_тестирование.pptx` — презентация для защиты.
- `test_plan.md` — план тестирования.
- `test_cases.csv` — 16 тест-кейсов.
- `coverage_matrix.csv` — матрица покрытия.
- `bug_reports.md` — шаблоны баг-репортов (неподтверждённые гипотезы).
- `performance_measurements.csv` — таблица для фактических замеров.
- `postman_collection.json` — коллекция запросов Full Results API.
- `api_tests.py` — автоматизированные проверки API.
- `.gitignore` — защита от публикации секретов.

## Объект тестирования
- Сайт: https://www.wolframalpha.com/
- API: `https://api.wolframalpha.com/v2/query`
- Документация: https://products.wolframalpha.com/api/documentation/
- Developer Portal: https://developer.wolframalpha.com/portal/myapps/

## Важное отличие: Wolfram ID и AppID
Wolfram ID — пользовательская учётная запись для входа в сервисы Wolfram. AppID создаётся в Developer Portal и идентифицирует приложение при обращении к API. AppID **не является JWT/access token пользователя**. Поэтому в проекте отдельно исследуются веб-сессия пользователя и доступ API с AppID. Не следует писать в отчёте, что сайт выдаёт JWT, если это не подтверждено официальной документацией.

## Как подготовиться
1. Откройте Wolfram|Alpha и зарегистрируйте собственный Wolfram ID при необходимости.
2. Войдите в Developer Portal: https://developer.wolframalpha.com/portal/myapps/
3. Создайте приложение (My Apps → создать AppID) и скопируйте AppID.
4. Не вставляйте AppID в публичные файлы. Установите его локально как переменную окружения.

### Windows PowerShell
```powershell
$env:WOLFRAM_APP_ID="ВАШ_APP_ID"
python -m pip install requests
python api_tests.py
```

### macOS / Linux
```bash
export WOLFRAM_APP_ID="ВАШ_APP_ID"
python -m pip install requests
python api_tests.py
```

Скрипт выполнит небольшое число учебных запросов. Не запускайте его в цикле и не используйте для нагрузочного тестирования.

## Как заполнить результаты
- В `test_cases.csv` укажите `Pass`, `Fail`, `Blocked` или `Not Run`, фактический результат и ссылку на скриншот.
- В `coverage_matrix.csv` обновите покрытие после согласования требований.
- В `performance_measurements.csv` занесите фактические замеры, не подставляйте вымышленные значения.
- В `bug_reports.md` оставляйте только воспроизводимые дефекты. Примеры BUG-01/02 — гипотезы, не подтверждённые баги.

## Публикация на GitHub
1. Создайте новый публичный репозиторий, например `wolfram-alpha-qa-testing`.
2. Загрузите файлы проекта, кроме секретов и личных данных.
3. Убедитесь, что AppID, пароль и email не попали в коммиты.
4. Вставьте ссылку на свой репозиторий в презентацию (последний слайд) и в описание учебной работы.
5. В README добавьте ФИО/группу только если это разрешено правилами учебного заведения.

## Ограничения
Это учебный проект, а не официальный аудит Wolfram Research. Результаты тестирования и производительности должны быть внесены после фактического запуска. Доступ к отдельным функциям API и квоты зависят от выбранного API-продукта и условий Wolfram.
