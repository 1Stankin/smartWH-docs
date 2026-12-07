# Your first putaway

When goods arrive, the operator chooses a bin and enters the planned quantity. The warehouse worker confirms how many units actually went into the bin. Stock changes only after confirmation.

## For operators

1. [Connect to the warehouse](index.md) and open **Товары** (Products). Find the incoming item by name, SKU or barcode. Check the unit of measure.
2. Choose **Разместить** (Put away), enter the quantity and select a bin with enough free space. If you already know the address, select the bin on the [warehouse map](../operator/map-and-stock.md) and click **Разместить сюда** (Put away here).
3. Click **Создать** (Create). Under **Задания** (Tasks), find the **Новое** (New) row and give the worker its task number.

## For warehouse workers

1. On the phone, open **Задания → Размещение** (Tasks → Putaway) and refresh the queue. Select the task by number. Check the item, shelf address and quantity.
2. Put the goods in the bin and enter the actual quantity. If you put away 8 of 10 planned units, enter `8`. If you could not put away any units, leave the task open and contact the operator.
3. Tap **Подтвердить размещение** (Confirm putaway). **Выполнено** (Done) means the server recorded the quantity entered. The remaining units require a separate task.

## Reconcile stock

Open the [log](../operator/tasks-and-log.md) on the computer and find the entry by item, address and time. The quantity of that item on the map should have increased by the number of units confirmed. If the connection dropped during confirmation, [check the task status](../storekeeper/operations.md) first.
