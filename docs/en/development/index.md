# Warehouse architecture

The operator creates tasks in the Qt application and the storekeeper confirms them on Android. In network mode both clients connect to the same FastAPI server. The server stores warehouse state in SQLite. When the operator creates a task, the phone retrieves it the next time it refreshes the list for that operation type.

Both clients and the backend in **1.0.0** share the same [API contract](api.md). The persistent local service uses `127.0.0.1:8000`. The disposable warehouse started by `python start_demo.py` uses `127.0.0.1:8010`. Configure HTTPS for remote sign-in. To sign in over USB, run `adb reverse tcp:8010 tcp:8010` and set the phone to `http://127.0.0.1:8010/`.

![Desktop and Android call FastAPI over HTTP. The server stores warehouse data in SQLite.](../../assets/diagrams/architecture.svg)

## Find the implementation

| Component | Responsibility | Entry point |
| --- | --- | --- |
| `smartWH-desktop` | Map, catalogue, task creation and confirmation, and journal. The controller passes operator actions to services and updates Qt models from the replies. | `src/maincontroller.cpp`, `src/apiclient.cpp` |
| `smartWH-android` | Task lists, product code checks, confirmation and voice stock queries. Connection settings select the data source. The client uses `GET /tasks`, `POST /tasks/{id}/scan`, `POST /tasks/{id}/confirm` and `GET /cells/{address}/stock`. | `di/AppContainer.kt` and `data/remote/WarehouseApi.kt` in the `com.onestankin.smartWH` package |
| `smartWH-backend` | Operation validation, available space, stock levels, task status and journal. The API serves both clients over the local network. | `server/main.py` for HTTP and operations, `server/db.py` for SQLite and seeding |

## What happens during a transfer

1. The desktop sends `POST /tasks` with type `move`, the SKU and quantity, and the source and destination addresses. Sending the `reset_token` from `GET /state` in `X-Warehouse-Token` prevents creation in a replacement warehouse. The server checks destination capacity, creates a `new` task and includes its quantity in incoming reservations. The units are still in the source cell.
2. A client submits `POST /tasks/{task_id}/confirm` with the open task’s `task_uid` in `X-Task-Uid`. The server opens a SQLite transaction, checks the task status, quantity and any supplied codes, debits the source and credits the destination. It marks the task `done` and appends one journal entry in that same transaction.
3. The reply contains both affected cells. Other clients see the new stock when they refresh. A repeated confirmation returns `already_done` and leaves stock unchanged.

## Dataset and refresh

On first launch the server loads `server/seed.json`. The bundled warehouse has 40 cells across two zones, 100 products and initial stock for 60 SKUs. Each `stock` row records the quantity of one product at one address. The `tasks` table tracks tasks and `log` records completed operations.

Each cell and SKU pair has one stock row. A transfer to an empty position preserves the lot. Mixing different lots sets `lot` to `null`.

The server uses SQLite schema version 9. Back up the database before upgrading. On startup, the server migrates schemas 5–8 in one transaction. Older entries can contain the posted quantity without the original plan.

## Refreshing the map and queue

An import or reset changes `reset_token`. Reload the map, catalogue, tasks and journal, and discard old pages and cursors. Start with `GET /tasks?limit=50` and pass `next_before_id` as `before_id` for the next page while `has_more` is true. Retain the `ETag` separately for each `GET /state` and `GET /tasks` query. Send it back in `If-None-Match` when repeating that exact query.

A replacement database can reuse a task number. Scanning, confirmation, cancellation and deletion require `X-Task-Uid`. For `409 stale_task`, close the stale card and refresh the queue. A `428 task_uid_required` response means the client must send the task UID.

```{toctree}
:maxdepth: 1

api
testing
```
