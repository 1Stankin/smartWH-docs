# Jury demonstration

The operator creates a task on the desktop. The warehouse worker confirms the putaway of six notebooks in bin `B-1-15` on Android. The desktop log shows the result. The separate live walkthrough below uses drinking water to demonstrate putaway, transfer, picking and an incorrect barcode.

{download}`Download the English overview (PDF, 5 slides) <../../assets/downloads/presentations/en.pdf>`

{download}`Download the team presentation in Russian (PDF, 9 slides) <../../assets/downloads/presentations/ru.pdf>`

## Warehouse tasks on desktop and Android

<video controls playsinline preload="metadata" aria-label="Warehouse tasks on desktop and Android" style="width: 100%; height: auto">
  <source src="../_static/warehouse-demo-h264.mp4" type="video/mp4">
  <source src="../_static/warehouse-demo.mp4" type="video/mp4">
  <track kind="captions" src="../_static/ru.vtt" srclang="ru" label="Русский">
  <track kind="captions" src="../_static/en.vtt" srclang="en" label="English" default>
</video>

<a href="../_static/warehouse-demo.mp4" download>Download the original (MP4)</a> · <a href="../_static/warehouse-demo-h264.mp4" download>Download H.264</a>

## Prepare

1. [Start the server and both clients](../getting-started/index.md) with a dedicated demo database and the bundled dataset. Check that `A-1-1` and `A-1-2` are empty.
2. Open the {download}`EAN-13 product labels <../../assets/downloads/labels/product_EAN13_labels.pdf>` and the {download}`QR bin labels <../../assets/downloads/labels/location_QR_labels.pdf>`. Use the labels for `SKU-0001` (code `2000000000015`) and `SKU-0002` (code `2000000000022`). The text printed under the `SKU-0001` barcode ends in `13`, while the bars encode `2000000000015`. For manual entry, use the code from the server’s product record (`…15`). For scanning, read the bars on the original label.
3. Show the desktop map alongside the task list on the phone. The operator creates tasks on the desktop and the storekeeper validates the code and confirms the operations on Android.

## Walkthrough

| Step | Action | Stock in `A-1-1` / `A-1-2` |
| --- | --- | --- |
| Putaway | On the computer create a task for 10 units of `SKU-0001` in `A-1-1`. On the phone tap the queue’s refresh icon in **Размещение** (Putaway), open the same task ID and confirm 10. [Detailed steps](../getting-started/first-task.md) | **10 / 0** |
| Transfer | On the map, select `A-1-1` → **Переместить** (Move) and create a task for 4 units to `A-1-2`. On the phone open the task under **Перемещение** (Transfer), check both bins and confirm 4. | **6 / 4** |
| Wrong item | Create a task to pick 3 units of `SKU-0001` from `A-1-2`. On the phone open **Отбор** (Pick), select the task, tap **Сканировать код** (Scan code) and scan the label for `SKU-0002`. Show the error and the bin quantities on the map. | **6 / 4** |
| Correct item | Scan the label for `SKU-0001` in the same task. Check the SKU at the top and the barcode under **Товар проверен** (Product verified). Check bin `A-1-2` and quantity `3`, then tap **Подтвердить отбор** (Confirm pick). | **6 / 1** |
| Journal | Show the three completed operations with their timestamps, product, bin addresses and quantities. | **6 / 1** |

**Voice query.** On the phone open **Остатки голосом → Назвать адрес** (Stock by voice → Say bin address) and say «Остатки в ячейке А-1-1». Show the recognized address `A-1-1`, the product «Вода питьевая» (drinking water) and the quantity of 6. Listen to the spoken answer and compare it with the map. [Scanning and voice stock queries](../storekeeper/scanning-and-voice.md)

## Check two failure cases through the API

The desktop form limits the quantity to available stock. To exercise the server directly, run the bundled `demo_run.py` from `smartWH-backend/server` against a **dedicated demo server**. Activate the Python environment and open `server` in two terminals. In the first terminal start an isolated warehouse on port `8011`.

```bash
python start_demo.py --port 8011
```

In a second terminal, also in `server`, run the script below. It starts with `POST /reset` and then reruns the entire sequence.

```bash
WMS_BASE=http://127.0.0.1:8011 python demo_run.py
```

Confirming a pick of 2 units from `A-1-2` returns `409` with `insufficient_stock`. Confirming the completed pick a second time returns `ok: false`. Both cases leave the bins at **6 / 1** and the journal at **3 entries**.
