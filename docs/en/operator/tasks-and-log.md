# Tasks and operation log

## Create a task

Select an item under **Товары** (Products), then select the operation. You can also start from a selected location on the map.

| Operation | Required details |
| --- | --- |
| **Разместить** (Place) | Item, quantity and destination. The form can suggest locations with enough space. |
| **Переместить** (Move) | Item, quantity, source and a different destination. |
| **Отобрать** (Pick) | Item, quantity and source location. |

Click **Создать** (Create). Under **Задания** (Tasks), the new row has status **Новое** (New). Give the storekeeper its task number. Stock changes when the actual quantity is confirmed.

![Task queue showing a selected open placement and three completed tasks](../../assets/screenshots/desktop/tasks.png)

## Confirm the actual quantity

1. Once the storekeeper reports the count, open **Задания**, select the new row and click **Подтвердить** (Confirm).
2. Check the operation, item and locations. Enter the quantity handled in **Фактически** (Actual). For a pick, scan the product barcode with a keyboard-input scanner or enter the code from the product details.
3. Click **Подтвердить** in the form. If the server reports a different item, check the label and retry with the correct barcode.

To withdraw an open task, select it and click **Отменить** (Cancel). Cancelled tasks remain available through the status filter.

## Verify the movement

Open **Журнал** (Log) and click **Обновить** (Refresh) if needed. Find the entry by time, item and locations. Match the recorded quantity to the confirmed count, then inspect the location on the map.

![Operation log showing a placement of ten units, a move of four and a pick of three](../../assets/screenshots/desktop/journal.png)
