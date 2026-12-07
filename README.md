# Smart Warehouse 1.0.0

[Документация на русском](https://1stankin.github.io/smartWH-docs/ru/) · [English documentation](https://1stankin.github.io/smartWH-docs/en/)

Оператор создаёт задания на карте склада. Кладовщик принимает их на Android, проверяет штрихкод и адрес ячейки, подтверждает количество. Сервер обновляет остатки и журнал операций.

## С чего начать

- [Быстрый старт](docs/ru/getting-started/index.md) поможет подключиться к существующему складу и принять первую поставку.
- [Руководство оператора](docs/ru/operator/index.md) объясняет, как найти товар, выдать задание и сверить движение в журнале.
- [Руководство кладовщика](docs/ru/storekeeper/index.md) охватывает очередь на Android, сканирование и подтверждение количества.
- [Руководство администратора](docs/ru/administration/index.md) описывает установку сервера, настройку доступа, импорт и резервное копирование.
- Для разработки и интеграции см. [архитектуру](docs/ru/development/index.md) и [справочник HTTP API](docs/ru/development/api.md).

## Локальная сборка документации

Из корня репозитория с Python 3.12 и [uv](https://docs.astral.sh/uv/) выполните

```bash
uv sync --locked
uv run python scripts/build.py
uv run python -m http.server 8088 --bind 127.0.0.1 --directory _build/html
```

Откройте [локальный сайт](http://127.0.0.1:8088/). Переключатель языка ведёт на ту же страницу в другой версии. Сборка проверяет соответствие разделов RU и EN, предупреждения Sphinx, внутренние ссылки, якоря и файлы для скачивания.

## Обновление и публикация

Статьи в [docs/ru](docs/ru/index.md) и [docs/en](docs/en/index.md) используют одинаковые относительные пути. Новую статью добавляйте в оба оглавления. Общие файлы находятся в `docs/assets`. При обновлении API сверяйте обе языковые версии с [контрактом сервера](https://github.com/1Stankin/smartWH-backend/blob/main/server/API.md).

GitHub Actions собирает обе языковые версии при изменениях в основной ветке и в pull request. После успешной проверки в `main` задание **Documentation** публикует содержимое `_build/html` на [GitHub Pages](https://1stankin.github.io/smartWH-docs/). Для повторной публикации откройте **Actions → Documentation → Run workflow** и выберите `main`.
