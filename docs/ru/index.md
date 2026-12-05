# Smart Warehouse

Оператор находит товар на карте склада и создаёт задание. Кладовщик видит его на телефоне. Оба приложения получают задания и остатки из одного склада.

:::{container} doc-routes

- [Запустить Smart Warehouse](getting-started/index.md)
  Подключите десктоп и телефон к одному серверу и создайте первое задание.
- [Посмотреть демонстрацию](demo/index.md)
  Проследите путь десяти единиц товара от размещения до отбора.

:::

## Руководства

- [Оператору склада](operator/index.md) — карта, остатки, задания и журнал в десктопном приложении.
- [Кладовщику](storekeeper/index.md) — список заданий, карточка товара и адреса на Android.
- [Разработчику](development/index.md) — устройство системы, справочник API и проверка складских операций.

```{figure} ../assets/screenshots/desktop/warehouse-map.png
:alt: Карта склада в десктопном приложении. Выбранная ячейка показывает товар и доступный остаток.
:target: operator/map-and-stock/
```

```{toctree}
:hidden:
:maxdepth: 2

getting-started/index
operator/index
storekeeper/index
development/index
demo/index
```
