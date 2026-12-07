# Map and stock balances

## Find an item

1. Open **Товары** (Products). Enter a product name, original label name, category, SKU or barcode.
2. Select a result. **Остатки по адресам** (Stock by location) shows the item details, total stock and quantities by bin. Hover over the product row or the item name in this panel to see its barcode.
3. To move or pick stock at a particular location, select that location's row. The task form uses it as the source.

```{screenshot} ../../assets/screenshots/desktop/products.png
:alt: Product catalogue showing the selected item and stock by location

Item details and stock by location
```

## Inspect a location

Open **Карта склада** (Warehouse map), enter an address in **Адрес, название или код товара** (Address, name or product code) and click **Найти** (Find). You can also click a location on the map. Its card lists the contents, total units, capacity and percentage occupied. The legend below the map explains the colours.

## Select an item in a mixed bin

Search the map by product name, SKU or barcode and click **Найти** (Find). Product search lists only locations with stock. Each result includes an address, SKU and quantity. Select a match from the list to highlight the corresponding item in the bin details.

If you click a bin with several items directly on the map, select an item in its contents first. This enables **Переместить** (Move) and **Отобрать отсюда** (Pick from here). Verify the source and SKU in the form. For example, a search for tea in a bin that also contains cables carries the tea SKU into the form. Use **Разместить сюда** (Place here) for an empty bin.

```{screenshot} ../../assets/screenshots/desktop/warehouse-map.png
:alt: Warehouse map showing a selected location and its contents
```

After a transfer, check both addresses. The source quantity drops by the number of units moved and the destination quantity increases by the same amount. If another device confirmed the task, click **Обновить** (Refresh) and compare the movement with the [log](tasks-and-log.md).

Zoom in with **+** or **Ctrl + mouse wheel**. Choose **Весь склад** (Entire warehouse) to return to the overview.
