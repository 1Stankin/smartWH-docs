# Labels and stock lookup

Products carry an **EAN-13 barcode**. Each location has a **QR code containing its address**. When picking, compare the code read by the scanner with the **Штрихкод** (Barcode) field in the task. On some demo labels the printed check digit differs from the one encoded in the bars. For manual entry, use the code shown in the task. When moving stock, compare the shelf addresses to the direction of the arrow on the task card.

| Action | Where to perform it in this version |
| --- | --- |
| Match the item | Find **Штрихкод** (Barcode) in the mobile task description and compare it with the scanner reading. |
| Validate a scanned barcode during a pick | Select **Штрихкод** in the desktop confirmation form. Use a keyboard-input scanner or type the digits. An incorrect product code keeps the task open. |
| Look up the contents of a location | Find the address in **Карта склада** (Warehouse map) on the desktop. Its card shows the items and their current quantities. |

Android build `d8106a7` has no camera scanner, voice query or spoken response. The [demo walkthrough and printable labels](../demo/index.md) cover the available barcode checks.
