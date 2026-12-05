# Working an assignment

Before handling stock, match the task number, **Новое** (New) status, item and unit of measure. The same list includes **Выполнено** (Done) and **Отменено** (Cancelled). If the card is already closed, ask the operator for the current task number.

| Mode | Reading the card | Warehouse action |
| --- | --- | --- |
| **Размещение** (Place) | Destination and quantity | Bring the item to the indicated location and count the units received. |
| **Перемещение** (Move) | Source on the left of the arrow, destination on the right | Check both locations and count the units moved. |
| **Отбор** (Pick) | Source, item and quantity | Match the label to the item on the task and count the units actually picked. |

Give the operator the task number, actual quantity and, for a pick, the product barcode. The current Android build displays task details. The operator records confirmation in the desktop client. Reload the task list afterwards to see **Выполнено** (Done). [Confirming a task on the desktop](../operator/tasks-and-log.md)
