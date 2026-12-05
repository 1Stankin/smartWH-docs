# Warehouse HTTP API

Source: `smartWH-backend/server/API.md`, commit `b26a37c8f65291880feaeb3bff490fa4ce6cdffc`. The examples retain the product names and messages returned by this version of the server.

Base URL: `http://<laptop-ip>:8000`. Open `/docs` on that server for the interactive reference or `/openapi.json` for the schema. Requests and responses use UTF-8 JSON. API errors carry the same two fields:

```json
{"detail": "Это другой товар: Рис длиннозёрный", "code": "wrong_product"}
```

Display `detail` to the user. Branch on the stable machine-readable `code`.

| Code | HTTP | Meaning |
| --- | --- | --- |
| `validation_error` | 422 | Incorrect type, `qty <= 0`, or unexpected fields |
| `missing_address` | 400 | A required address is missing |
| `invalid_address` | 400 | The address field does not apply to this operation |
| `same_address` | 400 | The transfer source and destination are the same |
| `code_required` | 400 | Trying to confirm a pick without a scanned product code |
| `scan_empty` | 400 | The scan request contains neither a code nor an address |
| `invalid_time` | 400 | A journal time filter has an invalid format |
| `cell_not_found` | 404 | Unknown cell |
| `product_not_found` | 404 | Unknown product |
| `task_not_found` | 404 | Unknown task |
| `unknown_code` | 404 / 409 | The catalogue has no matching barcode |
| `wrong_product` | 409 | The scanned code belongs to a different product |
| `wrong_address` | 409 | The scanned address identifies a different cell |
| `quantity_exceeded` | 409 | The actual quantity exceeds the task quantity |
| `insufficient_stock` | 409 | Too few units in stock |
| `capacity_exceeded` | 409 | The destination has insufficient space |
| `task_cancelled` | 409 | The task has been cancelled |
| `already_done` | 200 / 409 | A repeated confirmation returns `ok: false`; an attempt to cancel the completed task returns 409 |

## Warehouse state

### `GET /state?rows=true`

Returns the data needed to draw the warehouse map, including server-calculated totals.

- With `rows=false`, each cell contains its metrics and `skus` (number of different products). Omitting the product rows makes the response about 2.5 times smaller on the reference dataset. Fetch cell contents separately with `GET /cells/{address}/stock`.
- The server supports gzip when the client sends `Accept-Encoding: gzip`. The reference payload shrinks from 15.6 KB to 2.3 KB. Qt and OkHttp handle compression.
- The response includes an `ETag`. Send it back in `If-None-Match` on the next poll. When the warehouse is unchanged the server replies `304 Not Modified` with an empty body.
- The `version` counter changes together with the `ETag` when tasks are created, confirmed or cancelled, or the warehouse is reset.

```json
{
  "reset_token": "2026-12-05T13:42:37.154319+00:00",
  "version": 42,
  "cells": [
    {
      "address": "A-1-1", "zone": "A", "aisle": 1, "row": 1, "col": 1,
      "capacity": 100, "kind": "PICK_FACE",
      "total": 10, "reserved": 0, "free": 90, "fill_percent": 10,
      "rows": [
        {"sku": "SKU-0001", "name": "Вода питьевая", "barcode": "2000000000015",
         "unit": "шт.", "category": "Напитки", "qty": 10, "lot": "LOT-0001"}
      ]
    }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `rows` | Product rows with `qty > 0` |
| `col`, `row` | Rack number (1–20) and level (1 throughout the bundled dataset) |
| `fill_percent` | Occupied share of `capacity`, ready to display on the heat map |
| `reserved` | Incoming units from open placement and transfer tasks |
| `free` | Additional units the cell can accept, calculated as `capacity - total - reserved`. The value is `null` when capacity is unspecified. |
| `reset_token` | Changes after a warehouse reset or dataset import. Reload cells, products, tasks and journal entries when it changes. IDs can recur after a reset of the bundled dataset. |

### `GET /cells/{address}/stock`

Returns one cell in the same format as an item in `/state`. Addresses accept either case, Cyrillic letters and spaces around hyphens. For example, `а-1-1`, `A-1-1` and `A - 1 - 1` identify the same cell.

## Products

### `GET /products?q=&in_stock=&limit=&offset=`

- `q` matches a substring of the product name, SKU or barcode.
- `in_stock=true` filters to products with stock.
- `limit` ranges from 1 to 500 (default 100). Use `offset` to skip results.

```json
{"count": 1, "products": [
  {"sku": "SKU-0001", "name": "Вода питьевая", "barcode": "2000000000015",
   "unit": "шт.", "category": "Напитки", "total": 6}
]}
```

`count` is the total number of matches before pagination.

### `GET /products/by-code/{code}`

Looks up the scanned barcode. Returns 404 `unknown_code` when the catalogue has no match.

### `GET /products/{sku}/stock`

Returns the locations and stock quantities for one product. An unknown SKU returns 404 `product_not_found`.

```json
{
  "sku": "SKU-0001", "name": "Вода питьевая", "barcode": "2000000000015",
  "unit": "бут.", "category": "Напитки", "total": 7,
  "locations": [
    {"address": "A-1-1", "capacity": 100, "qty": 6, "lot": null, "updated_at": null},
    {"address": "A-1-2", "capacity": 100, "qty": 1, "lot": null, "updated_at": null}
  ]
}
```

### `GET /placement/suggest?sku=SKU-0001&qty=5`

Ranks cells for receiving the requested units. Cells already holding the product come first, followed by `PICK_FACE` cells, with more free space preferred. The server calculates `free` as `capacity - used - reserved` and accounts for incoming open tasks when checking available space.

```json
{"sku": "SKU-0001", "name": "Вода питьевая", "qty": 5,
 "suggestions": [
   {"address": "A-1-2", "zone": "A", "kind": "PICK_FACE",
    "capacity": 100, "used": 1, "reserved": 0, "free": 99, "already_here": 1}
 ]}
```

## Tasks

### `POST /tasks` → 201

The following lines are three separate requests:

```json
{"type": "place", "to_address": "A-1-1", "sku": "SKU-0001", "qty": 10}
{"type": "move",  "from_address": "A-1-1", "to_address": "A-1-2", "sku": "SKU-0001", "qty": 4}
{"type": "pick",  "from_address": "A-1-2", "sku": "SKU-0001", "qty": 3}
```

A `place` task requires `to_address`, a `pick` requires `from_address`, and a `move` requires both. An inapplicable field, such as a source address on a placement, returns 400 `invalid_address`. A transfer to the same cell returns 400 `same_address`.

For placement and transfer, the server checks destination capacity **at creation**. It counts existing stock and incoming tasks with status `new`. If a cell holds at most 100 units and two tasks each request placement of 60, the second is rejected with 409 `capacity_exceeded`. The error details give the capacity, occupied units, open-task reservations and remaining space. Cancelling an open task releases its reservation.

```json
{
  "id": 1, "type": "place", "type_label": "Размещение",
  "from_address": null, "to_address": "A-1-1",
  "qty": 10, "status": "new",
  "sku": "SKU-0001", "product_name": "Вода питьевая",
  "barcode": "2000000000015", "unit": "шт.",
  "created_at": "2026-12-05T09:12:00+00:00", "done_at": null,
  "cancelled_at": null, "scanned_code": null, "scanned_address": null
}
```

### `GET /tasks?status=&type=`

Lists tasks, newest first. Available `status` filters: `new`, `done`, `cancelled`. Available `type` filters: `place`, `move`, `pick`.

### `GET /tasks/{task_id}`

Returns one task.

### `DELETE /tasks/{task_id}`

Removes the task from the list. Stock quantities stay the same. Removing a new task releases the space reserved at the destination. Existing journal entries for completed operations are kept. Repeating the deletion returns HTTP 200 with `already: true`.

```json
{"ok": true, "deleted": 7, "status": "new", "already": false,
 "note": "Остатки не изменились, журнал сохранён"}
```

### `POST /tasks/{task_id}/scan`

Checks the product code or cell address before execution. Stock stays the same.

```json
{"scanned_code": "2000000000015", "scanned_address": "A-1-2"}
```

```json
{
  "ok": true, "task": 3, "match": true,
  "product": {"sku": "SKU-0001", "name": "Вода питьевая",
              "barcode": "2000000000015", "unit": "шт.", "category": "Напитки"},
  "expected_addresses": ["A-1-2"],
  "scanned_address": "A-1-2"
}
```

| Condition | Response |
| --- | --- |
| Another product's barcode | 409 `wrong_product` |
| Unknown barcode | 409 `unknown_code` |
| Wrong cell | 409 `wrong_address` |
| Empty request | 400 `scan_empty` |
| Cancelled task | 409 `task_cancelled` |
| Completed task | 200 `{"ok": false, "code": "already_done"}` |

### `POST /tasks/{task_id}/cancel`

Cancels an unfinished task. This operation is idempotent. Attempting to cancel a completed task returns 409 `already_done`.

```json
{"ok": true, "status": "cancelled", "task": 4, "already": false}
```

### `POST /tasks/{task_id}/confirm`

```json
{"scanned_code": "2000000000015", "scanned_address": "A-1-2", "actual_qty": 3}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `scanned_code` | For `pick` | Product barcode. Whenever supplied, it is checked, including during placement and transfer. |
| `scanned_address` | No | Address read from the cell QR code, checked against the task address |
| `actual_qty` | No | Actual quantity. Defaults to the planned task `qty`. |

On success:

```text
{
  "ok": true, "task": 3, "type": "pick", "moved": 3, "product": "Вода питьевая",
  "cells": [
    {"address": "A-1-2", "zone": "A", "row": 1, "col": 2, "capacity": 100,
     "kind": "PICK_FACE", "total": 1, "fill_percent": 1, "rows": [...]}
  ]
}
```

`cells` contains the affected cells after the operation so the client can update its map immediately. The example abbreviates the nested `rows` array.

| Condition | Response |
| --- | --- |
| Another product's barcode | 409 `wrong_product` |
| Unknown barcode | 409 `unknown_code` |
| Wrong cell | 409 `wrong_address` |
| Insufficient stock | 409 `insufficient_stock` |
| Insufficient destination space | 409 `capacity_exceeded` |
| Cancelled task | 409 `task_cancelled` |
| Completed task | 200 `{"ok": false, "code": "already_done"}` |

The server guarantees that repeating the confirmation leaves stock unchanged.

## Journal

### `GET /log`

| Query parameter | Meaning |
| --- | --- |
| `limit` | 1–1,000, default 100 |
| `offset` | Number of matching entries to skip, default 0 |
| `task_id` | Entries for a single task |
| `type` | `place`, `move` or `pick` |
| `address` | Entries with the address as source or destination. Cyrillic addresses are accepted. |
| `since`, `before` | Time bounds in ISO 8601 format, for example `2026-12-05T10:00:00+00:00` |

```json
{
  "count": 3,
  "entries": [
    {"id": 3, "task_id": 3, "type": "pick", "type_label": "Отбор",
     "from_address": "A-1-2", "to_address": null,
     "sku": "SKU-0001", "product_name": "Вода питьевая", "unit": "бут.",
     "qty": 3, "ts": "2026-12-05T09:20:11+00:00"}
  ]
}
```

`count` is the total number of matches before pagination. Entries are ordered newest first, with ISO 8601 timestamps in UTC. Successful operations create journal entries. Cancellations, rejected operations and repeated confirmations leave the journal unchanged.

## Service and dataset

### `GET /`

Returns the service name, version and links to the interactive documentation and warehouse state.

```json
{"service": "wms", "version": "1.0.0", "docs": "/docs", "state": "/state"}
```

### `GET /health`

```json
{"ok": true, "service": "wms"}
```

### `POST /dataset/import`

Replaces the warehouse cells, catalogue and initial stock, and clears tasks and journal entries. Clients should ask the operator for confirmation before submitting. Send the dataset directly in the request body.

| Content type | Body |
| --- | --- |
| `application/json` | An object in `server/seed.json` format with `cells`, `products` and `stock` arrays. |
| `application/json` | An object shaped as `{"csv":{"locations.csv":"…","products.csv":"…","inventory_initial.csv":"…"}}`. Values are complete UTF-8 CSV files with the headers from `server/data/`. |
| `application/zip` | A ZIP containing those three CSV files in the same directory, including a nested directory. The archive may also contain label PDFs and supporting files. |

```json
{"ok":true,"cells":40,"products":100,"stock_rows":60,"units":720,"reset_token":"2026-12-05T13:42:37.154319+00:00"}
```

`stock_rows` counts stock records; `units` sums their quantities. The server validates the dataset before replacing the warehouse. If validation fails, existing stock, tasks and journal entries are preserved. Errors use the usual `code` and `detail` fields.

| HTTP | Code | Cause |
| --- | --- | --- |
| 413 | `dataset_too_large` | Request body exceeds 16 MiB |
| 415 | `unsupported_format` | Unsupported content type |
| 422 | `invalid_dataset` | Damaged file, incomplete CSV set or inconsistent data |

After import, reload the catalogue, map, tasks and journal. The imported dataset survives a normal service restart and becomes the baseline for `POST /reset`.

### `POST /reset`

Restores the last imported dataset. Before the first import, the service uses its bundled `seed.json`. Reset clears and repopulates the tables in one transaction. Concurrent requests see either the previous state or the restored one. The database file stays in place.

```json
{"ok": true, "reset_token": "2026-12-05T13:42:37.154319+00:00", "message": "Склад сброшен к стартовым данным"}
```

The returned `reset_token` matches the value now served by `/state`. Clients can invalidate cached data immediately.

## Client integration rules

1. Read stock quantities, totals and fill percentages from the warehouse state.
2. Let the server decide whether an operation passes validation.
3. Polling `/state` every 1.5–2 seconds is sufficient.
4. Read the barcode printed on the product label. The source `products.csv` can contain an incorrect check digit.
5. Handle errors using `code` and show `detail` to the user.
6. Journal timestamps are in UTC. Format them for display in the client.
7. Send only documented fields. Unexpected request fields return 422.
8. Reload the map, catalogue, tasks and journal when `reset_token` changes. Matching IDs can refer to records from different datasets.
