# Smart Warehouse

:::{container} home-intro

Оператор выдаёт задания с компьютера, кладовщик видит их на Android. Общий сервер хранит остатки по ячейкам и журнал складских операций.

:::

::::{container} home-routes

:::{container} home-card home-start

[Быстрый старт](getting-started/index.md)

Подключите оба приложения к тестовому складу и создайте первое задание.

:::

:::{container} home-card home-operator

[Оператору](operator/index.md)

Найдите товар, выдайте задание и сверьте остатки на карте.

:::

:::{container} home-card home-worker

[Кладовщику](storekeeper/index.md)

Откройте задание на телефоне и проверьте товар и адрес ячейки.

:::

:::{container} home-card home-dev

[Разработчику](development/index.md)

Изучите устройство системы, HTTP API и проверки складских операций.

:::

::::

::::{container} home-panels

:::{container} home-map

```{rubric} Карта склада
:heading-level: 2
```

Выберите ячейку, чтобы узнать, какой товар в ней хранится и сколько единиц доступно.

```{figure} ../assets/screenshots/desktop/warehouse-map.png
:alt: Десктопное приложение с выбранной ячейкой и её содержимым. Открыть руководство по карте.
:target: operator/map-and-stock/
```

[Как найти товар на карте](operator/map-and-stock.md)

:::

:::{container} home-demo

```{rubric} Демонстрация
:heading-level: 2
```

Как меняются остатки питьевой воды при трёх операциях на тестовом складе.

| Операция | A-1-1 | A-1-2 |
| :--- | ---: | ---: |
| Разместить 10 | 10 | 0 |
| Переместить 4 | 6 | 4 |
| Отобрать 3 | 6 | 1 |

[Посмотреть демонстрацию](demo/index.md)

:::

::::

```{toctree}
:hidden:
:maxdepth: 2

getting-started/index
operator/index
storekeeper/index
development/index
demo/index
```
