# Working an assignment

Before handling stock, match the task number, **Новое** (New) status, item and unit of measure. The same list includes **Выполнено** (Done) and **Отменено** (Cancelled). If the card is already closed, ask the operator for the current task number.

| Mode | Reading the card | Warehouse action |
| --- | --- | --- |
| **Размещение** (Place) | Destination and quantity | Bring the item to the indicated location and count the units received. |
| **Перемещение** (Move) | Source on the left of the arrow, destination on the right | Check both locations and count the units moved. |
| **Отбор** (Pick) | Source, item and quantity | Match the label to the item on the task and count the units actually picked. |

For a pick, [validate the product code](scanning-and-voice.md) and match **Ячейка отбора** (Pick bin) to the address on the shelf. Tap the pencil beside the address to edit it.

```{screenshot} ../../assets/screenshots/android/pick-task.png
:alt: Pick task showing the item, bin, quantity and barcode field
:width: 320px

Pick task before barcode verification
```

Under **Количество** (Quantity), enter the actual number of units handled, from 1 to the planned quantity, or use **−** and **+**. Tap the button at the bottom for your operation — **Подтвердить размещение** (Confirm putaway), **Подтвердить перемещение** (Confirm transfer) or **Подтвердить отбор** (Confirm pick).

After a successful operation the phone returns to the list. The task shows **Выполнено** (Done), and the operator can verify the result on the map and in the [journal](../operator/tasks-and-log.md). If a code, bin or quantity is rejected, correct the indicated value before confirming.

If the actual quantity is below the plan, the server closes the task for the quantity entered. The card shows both the actual and planned quantities. Ask the operator for a separate task for the remaining units.

## Interrupted connections and warehouse changes

- After a dropped connection, the app may retry a queue, task or stock lookup once. It never automatically resubmits a confirmation.
- If the status changes to **Уточняется** (Checking), wait for the automatic check or tap **Проверить статус** (Check status). Only confirm again if the server reports the task is still open. Do not move the goods twice.
- If the operator cancels an open task, the card shows **Отменено** (Cancelled). A stale card closes if the warehouse has been replaced. Reopen the task from the refreshed queue and check the item and bin even when the task number matches.
