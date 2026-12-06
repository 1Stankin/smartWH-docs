# Smart Warehouse 1.0.0

[Документация на русском](https://1stankin.github.io/smartwh-site/ru/) · [English documentation](https://1stankin.github.io/smartwh-site/en/) · [Демонстрация](https://1stankin.github.io/smartwh-site/ru/demo/)

Оператор создаёт задания на карте склада. Кладовщик принимает их на Android, проверяет штрихкод и адрес ячейки, подтверждает количество. Сервер обновляет остатки и журнал операций.

## Материалы для жюри

- [Презентация команды «1Станкин», 9 слайдов](docs/assets/downloads/presentations/ru.pdf)
- [Видео работы на компьютере и телефоне, 1 минута 50 секунд](docs/assets/video/warehouse-demo.mp4)
- [Скачать материалы 1.0.0, включая копию видео H.264](https://github.com/1Stankin/smartWH-docs/releases/tag/v1.0.0)
- [Сценарий проверки размещения, перемещения и отбора](docs/ru/demo/index.md)

## Запуск системы

Установите три компонента версии 1.0.0 из выпусков [сервера](https://github.com/1Stankin/smartWH-backend/releases/tag/v1.0.0), [десктопа](https://github.com/1Stankin/smartWH-desktop/releases/tag/v1.0.0) и [Android](https://github.com/1Stankin/smartWH-android/releases/tag/v1.0.0). Для скачивания из приватных репозиториев войдите в GitHub с доступом к проекту.

[Быстрый старт](docs/ru/getting-started/index.md) проведёт через запуск временного склада и подключение телефона по USB. [Первое задание](docs/ru/getting-started/first-task.md) позволяет сверить результат на двух устройствах.

## Локальная сборка документации

Из корня репозитория с Python 3.12 и [uv](https://docs.astral.sh/uv/) выполните

```bash
uv sync --locked
uv run python scripts/build.py
uv run python -m http.server 8088 --bind 127.0.0.1 --directory _build/html
```

Откройте [локальный сайт](http://127.0.0.1:8088/). Переключатель языка ведёт на ту же страницу в другой версии. Сборка проверяет соответствие разделов RU и EN, предупреждения Sphinx, внутренние ссылки, якоря и мультимедиа.

## Обновление и публикация

Статьи в [docs/ru](docs/ru/index.md) и [docs/en](docs/en/index.md) используют одинаковые относительные пути. Новую статью добавляйте в оба оглавления. Общие файлы находятся в `docs/assets`. При обновлении API сверяйте обе языковые версии с [контрактом сервера](https://github.com/1Stankin/smartWH-backend/blob/main/server/API.md).

GitHub Actions проверяет обе версии при изменении основной ветки. Готовый сайт публикуется из корня ветки `main` отдельного репозитория [smartwh-site](https://github.com/1Stankin/smartwh-site). Для обновления скопируйте в него содержимое `_build/html`, сохраните файл `.nojekyll`, проверьте изменения и отправьте их в основную ветку. GitHub Pages раздаёт статические страницы, изображения, презентации и видео.
