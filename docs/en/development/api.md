# Warehouse HTTP API 1.0.0

The persistent local service runs at `http://127.0.0.1:8000`. The disposable server started by `python start_demo.py` listens at `http://127.0.0.1:8010`. Use HTTPS for remote sign-in. Open `/docs` on the server for the interactive reference or `/openapi.json` for the schema. Requests and responses use UTF-8 JSON. Errors contain a message and a code.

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
| `task_uid_required` | 428 | Missing `X-Task-Uid` for an existing task |
| `stale_task` | 409 | The task UID no longer matches the open card |
| `stale_warehouse` | 409 | The warehouse has changed since the client obtained `X-Warehouse-Token` |
| `task_not_found` | 404 | Unknown task |
| `unknown_code` | 404 / 409 | The catalogue has no matching barcode |
| `wrong_product` | 409 | The scanned code belongs to a different product |
| `wrong_address` | 409 | The scanned address identifies a different cell |
| `quantity_exceeded` | 409 | The actual quantity exceeds the task quantity |
| `insufficient_stock` | 409 | Too few units in stock |
| `capacity_exceeded` | 409 | The destination has insufficient space |
| `task_cancelled` | 409 | The task has been cancelled |
| `already_done` | 200 / 409 | A repeated confirmation returns `ok: false`; an attempt to cancel the completed task returns 409 |

## Employee accounts

In `smartWH-backend/server`, activate the server environment and use the same `WMS_DB` as the running service. Create the first administrator with `python create_admin.py --login admin --name "Administrator"` and enter the password twice when prompted. Send `Authorization: Bearer <token>` with authenticated requests. Sessions last 12 hours.

| Endpoint | JSON fields | Result |
| --- | --- | --- |
| `POST /auth/login` | `login`, `password` | 200 with `token`, `name`, `login`, `role` and `expires_at` in UTC |
| `GET /employees` | None | 200 with an `employees` array of employee names and logins, sorted by name and login. Administrator only. |
| `POST /employees/invitations` | `{}` | 201 with `code`, `expires_at` in UTC and `qr_png_base64`. Administrator only. |
| `POST /auth/register` | `code`, `name`, `login`, `password` | 201 with a new `employee` session |
| `POST /auth/logout` | `{}` | 200 with `{"ok":true}`. Revokes this session. |

An invitation is valid for 24 hours and can be used once. The server returns a Base64-encoded PNG without a data URI prefix. Its QR payload is `smartwh:invite:v1:<CODE>`. Submit the 12 hexadecimal digits in `code`. Letter case and spaces between groups are ignored. Logins are case-insensitive and contain 1–64 characters. Names contain 1–100 characters and new passwords must contain 10–256 characters. A login conflict leaves the invitation usable.

Until the first administrator is created, anyone with server access can create, cancel or delete tasks, import a dataset or reset the warehouse. Creating an administrator restricts those actions to administrators. Guests can still read warehouse data, scan and confirm tasks. If the caller supplies a session when confirming a task, the server verifies it and records the employee. Imports and resets preserve accounts, invitations and sessions.

| HTTP | Code | Cause |
| --- | --- | --- |
| 400 | `invalid_code` | Invalid, expired or used invitation |
| 401 | `invalid_credentials` | Incorrect login or password |
| 401 | `login_required`, `invalid_session` | Sign-in required or session no longer valid |
| 403 | `admin_required` | Administrator role required |
| 409 | `login_taken` | Login already in use |

## Warehouse state

### `GET /state?rows=true`

Returns the data needed to draw the warehouse map, including server-calculated totals.

- With `rows=false`, each cell contains its metrics and `skus` (number of different products). Fetch its contents with `GET /cells/{address}/stock`.
- Send `Accept-Encoding: gzip` to allow compression.
- Return the response `ETag` in `If-None-Match` on subsequent requests with the same `rows` value. An unchanged response returns `304 Not Modified` with an empty body.
- The `version` counter changes when tasks are created, confirmed, cancelled or deleted, or the warehouse is imported or reset.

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
         "unit": "бут.", "category": "Напитки", "qty": 10, "lot": null}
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
| `reset_token` | Changes after a warehouse reset or dataset import. Reload cells, products, tasks and journal entries when it changes. Task numbers keep increasing after a reset or import within the same database. A new database can reuse a number. |

### `GET /cells/{address}/stock`

Returns one cell in the same format as an item in `/state`. Addresses accept either case, Cyrillic letters and spaces around hyphens. For example, `а-1-1`, `A-1-1` and `A - 1 - 1` identify the same cell.

## Products

### `GET /products?q=&in_stock=&limit=&offset=`

- `q` accepts up to 100 characters and searches the display name, original label (`source_name`), SKU and barcode.
- `in_stock=true` filters to products with stock.
- `limit` ranges from 1 to 500 (default 100). Use `offset` to skip results.

```json
{"reset_token":"2026-12-05T13:42:37.154319+00:00", "count": 1, "products": [
  {"sku": "SKU-0001", "name": "Вода питьевая", "barcode": "2000000000015",
   "unit": "бут.", "category": "Напитки", "source_name": null, "total": 6}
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

Every task has a numeric `id` for URLs and an immutable `task_uid` of 32 hexadecimal digits. A replacement database can reuse a number. **Send `X-Task-Uid` with the `task_uid` from the open task** on `POST /tasks/{id}/scan`, `POST /tasks/{id}/confirm`, `POST /tasks/{id}/cancel` and `DELETE /tasks/{id}`. On `409 stale_task`, close the card and refresh the queue. Never retry an old command with a replacement UID.

### `POST /tasks` → 201

Send the `reset_token` from `GET /state` in the optional `X-Warehouse-Token` header. If the warehouse changed while the operator was filling out the form, the server returns `409 stale_warehouse`. Omitting this header skips the check.

Both `qty` and any supplied `actual_qty` must be integers between 1 and 100,000. The actual quantity cannot exceed the plan. A placement cannot bring the warehouse total above 2,147,483,647 units.

Each line is a separate request.

```text
{"type": "place", "to_address": "A-1-1", "sku": "SKU-0001", "qty": 10}
{"type": "move",  "from_address": "A-1-1", "to_address": "A-1-2", "sku": "SKU-0001", "qty": 4}
{"type": "pick",  "from_address": "A-1-2", "sku": "SKU-0001", "qty": 3}
```

A `place` task requires `to_address`, a `pick` requires `from_address`, and a `move` requires both. An inapplicable field, such as a source address on a placement, returns 400 `invalid_address`. A transfer to the same cell returns 400 `same_address`.

For placement and transfer, the server checks destination capacity **at creation**. It counts existing stock and incoming tasks with status `new`. If a cell holds at most 100 units and two tasks each request placement of 60, the second is rejected with 409 `capacity_exceeded`. The error details give the capacity, occupied units, open-task reservations and remaining space. Cancelling an open task releases its reservation.

```json
{
  "id": 1, "task_uid": "602dbe4d05714c38a0c51bde292dcba7", "type": "place", "type_label": "Размещение",
  "from_address": null, "to_address": "A-1-1",
  "qty": 10, "planned_qty": 10, "actual_qty": null, "status": "new",
  "sku": "SKU-0001", "product_name": "Вода питьевая",
  "barcode": "2000000000015", "unit": "бут.",
  "created_at": "2026-12-05T09:12:00+00:00", "done_at": null,
  "cancelled_at": null, "scanned_code": null, "scanned_address": null
}
```

### `GET /tasks?type=place&limit=50`

Tasks are ordered by descending `id`. Optionally filter by `status` (`new`, `done`, `cancelled`) and `type` (`place`, `move`, `pick`). Omit `limit` for all matches or request 1–500 items per page.

The response includes `tasks`, `reset_token` and `new_count`. The count covers all open tasks in the warehouse regardless of filters. When `has_more` is true, keep the same filters and set `before_id` to `next_before_id`. The server returns only tasks with smaller IDs. The last page has `next_before_id: null`. On a changed `reset_token`, discard the old pages and cursor and start again. Reuse the `ETag` in `If-None-Match` only for the same query. An unchanged page returns HTTP 304 with no body.

### `GET /tasks/{task_id}`

The creation, list and single-task responses expose the same quantity fields.

| Field | New or cancelled | Completed |
| --- | --- | --- |
| `planned_qty` | Original plan | Original plan, or `null` for tasks completed before schema version 7 |
| `actual_qty` | `null` | Quantity posted to stock |
| `qty` | Original plan | Quantity posted to stock, retained for compatibility |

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
              "barcode": "2000000000015", "unit": "бут.", "category": "Напитки"},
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

If the response is lost, read `GET /tasks/{task_id}` and compare `task_uid` with the original. If it matches and the status is `done`, use `actual_qty`. A repeated confirmation leaves stock unchanged.

## Journal

### `GET /log`

New entries include `task_uid`, `planned_qty` and the posted `qty`. Older records can have null fields. Only administrators receive `scanned_code` and `scanned_address`. The `employee_name` and `employee_id` fields are null on guest reads, anonymous confirmations and legacy entries without employee information. Time filters include `since` and exclude `before`. Dates without a time zone are interpreted as UTC.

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

### `GET /dataset/export`

Downloads `warehouse-dataset.json` in `seed.json` format. The `cells`, `products` and `stock` arrays contain a snapshot of all cells, the catalogue and current stock, including lot and update time. Accounts, tasks and journal entries are excluded. The import limit is 16 MiB.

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
3. Use `If-None-Match` to refresh the map and task queue.
4. Read the barcode printed on the product label. The source `products.csv` can contain an incorrect check digit.
5. Handle errors using `code` and show `detail` to the user.
6. Journal timestamps are in UTC. Format them for display in the client.
7. Send only documented fields. Unexpected request fields return 422.
8. Reload the map, catalogue, tasks and journal when `reset_token` changes. Matching IDs can refer to records from different datasets.
