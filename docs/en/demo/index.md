# Jury demonstration

Follow one product on the map. Put away 10 units of drinking water in `A-1-1`, move 4 to `A-1-2`, then pick 3. After the three operations, the first bin holds **6** units and the second holds **1**.

{download}`Download the jury presentation (PDF, 5 slides) <../../assets/downloads/presentations/en.pdf>`

## Warehouse tasks on desktop and Android

<video controls playsinline preload="metadata" aria-label="Warehouse tasks on desktop and Android" style="width: 100%; height: auto">
  <source src="../_static/warehouse-demo.mp4" type="video/mp4">
  <track kind="captions" src="../_static/ru.vtt" srclang="ru" label="Русский">
  <track kind="captions" src="../_static/en.vtt" srclang="en" label="English" default>
</video>

<a href="../_static/warehouse-demo.mp4" download>Download the screencast (MP4)</a>

## Prepare

1. [Start the server and both clients](../getting-started/index.md) with a dedicated demo database and the bundled dataset. Check that `A-1-1` and `A-1-2` are empty.
2. Open the {download}`EAN-13 product labels <../../assets/downloads/labels/product_EAN13_labels.pdf>` and the {download}`QR bin labels <../../assets/downloads/labels/location_QR_labels.pdf>`. Use the labels for `SKU-0001` (code `2000000000015`) and `SKU-0002` (code `2000000000022`). The text printed under the `SKU-0001` barcode ends in `13`, while the bars encode `2000000000015`. For manual entry, use the code from the server’s product record (`…15`). For scanning, read the bars on the original label.
3. Show the desktop map alongside the task list on the phone. This Android build displays tasks. Use the desktop client to confirm quantities and enter product codes.

## Walkthrough

| Step | Action | Stock in `A-1-1` / `A-1-2` |
| --- | --- | --- |
| Putaway | Create a task for 10 units of `SKU-0001` in `A-1-1`. Show its ID on the phone, then confirm 10 on the desktop. [Detailed steps and button labels](../getting-started/first-task.md) | **10 / 0** |
| Transfer | On the map, select `A-1-1` → **Переместить** (Move). Set `A-1-2` as the destination and enter a quantity of 4. Create the task and confirm it from the queue. | **6 / 4** |
| Wrong item | Create a task to pick 3 units of `SKU-0001` from `A-1-2`. Enter the code for `SKU-0002` when confirming it. Show the error and the bin quantities. | **6 / 4** |
| Correct item | Enter the code for `SKU-0001` in the same task and confirm 3 units. Open both bins on the map. | **6 / 1** |
| Journal | Show the three completed operations with their timestamps, product, bin addresses and quantities. | **6 / 1** |

**Voice and camera.** The jury brief asks the storekeeper to say «Остатки в ячейке А-1-1» (Stock in bin A-1-1) and expects the product and quantity of 6 both on screen and spoken aloud. Android revision `d8106a7` has no camera scanner, speech recognition or spoken response. The map and `GET /cells/A-1-1/stock` show the bin contents.

## Check two failure cases through the API

The desktop form limits the quantity to available stock. To exercise the server directly, run the bundled `demo_run.py` from `smartWH-backend/server` against a **dedicated demo server**. In a terminal opened in `server`, start a second instance with its own database:

```bash
WMS_DB=demo-rehearsal.db ../.venv/bin/python -m uvicorn main:app --host 127.0.0.1 --port 8010
```

In a second terminal, also in `server`, run the script below. It starts with `POST /reset` and then reruns the entire sequence.

```bash
WMS_BASE=http://127.0.0.1:8010 ../.venv/bin/python demo_run.py
```

Confirming a pick of 2 units from `A-1-2` returns `409` with `insufficient_stock`. Confirming the completed pick a second time returns `ok: false`. Both cases leave the bins at **6 / 1** and the journal at **3 entries**.
