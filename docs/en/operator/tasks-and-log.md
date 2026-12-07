# Tasks and operation log

## Create a task

Select an item under **Товары** (Products), then select the operation. You can also start from a selected location on the map.

| Operation | Required details |
| --- | --- |
| **Разместить** (Place) | Item, quantity and destination. The form can suggest locations with enough space. |
| **Переместить** (Move) | Item, quantity, source and a different destination. |
| **Отобрать** (Pick) | Item, quantity and source location. |

Click **Создать** (Create). Under **Задания** (Tasks), the new row has status **Новое** (New). Give the storekeeper its task number. Stock changes when the actual quantity is confirmed.

If the server did not confirm creation, refresh the queue and check whether the task appeared before submitting again. Otherwise you may create a duplicate. If the client reports a warehouse change, refresh and reopen the task. The same task number can occur in different warehouses.

```{screenshot} ../../assets/screenshots/desktop/tasks.png
:alt: Task queue with a status filter and action buttons
```

## Confirm the actual quantity

If the storekeeper confirmed the task on the phone, refresh the journal and check the result. To confirm an open task on the desktop, follow these steps.

1. Once the storekeeper reports the count, open **Задания**, select the new row and click **Подтвердить** (Confirm).
2. Check the operation, item and locations. Enter the quantity handled in **Фактически** (Actual). For a pick, scan the product barcode with a keyboard-input scanner or enter the code from the product details.
3. Click **Подтвердить** in the form. If the server reports a different item, check the label and retry with the correct barcode.

To withdraw an open task, select it and click **Отменить** (Cancel). Cancelled tasks remain available through the status filter. Cancelling leaves balances unchanged. **Удалить** (Delete) permanently removes the task from the list. Deleting a completed task preserves its stock movement and log entry.

## Verify the movement

Open **Журнал** (Log) and click **Обновить** (Refresh) if needed. Home and Log display the latest 100 operations. Find the entry by time, item and locations. Hover over the row to see the task number. Check the logged quantity against the actual count, then inspect the location on the map. Sign in to see the worker’s name in **Исполнитель** (Worker) for movements they confirmed while signed in.

While the window is visible, the client checks stock about every three seconds. Home also refreshes the queue and log. Tasks and Log each refresh their own list. If the last check is marked **Устарели** (Stale), restore the connection and click **Обновить** before starting a new operation.

```{screenshot} ../../assets/screenshots/desktop/journal.png
:alt: Operation log showing movement type, locations and actual quantity
```
