# Warehouse architecture

The operator works in the Qt application and the storekeeper opens tasks on Android. In network mode both clients send HTTP requests to the same FastAPI server. The server stores warehouse state in SQLite. When the operator creates a task, the phone retrieves it the next time it loads the list for that operation type.

![Desktop and Android call FastAPI over HTTP. The server stores warehouse data in SQLite.](../../assets/diagrams/architecture.svg)

## Find the implementation

| Component | Responsibility | Entry point |
| --- | --- | --- |
| `smartWH-desktop` | Map, catalogue, task creation and confirmation, and journal. The controller passes operator actions to services and updates Qt models from the replies. | `src/maincontroller.cpp`, `src/apiclient.cpp` |
| `smartWH-android` | Task lists and task details. `AppContainer` selects a local demo repository or `RemoteTaskRepository` based on the URL configured at build time. The network client in revision `d8106a7` reads `GET /tasks` filtered by operation type. | `di/AppContainer.kt` and `data/remote/WarehouseApi.kt` in the `com.onestankin.smartWH` package |
| `smartWH-backend` | Operation validation, available space, stock levels, task status and journal. The API serves both clients over the local network. | `server/main.py` for HTTP and operations, `server/db.py` for SQLite and seeding |

## What happens during a transfer

1. The desktop sends `POST /tasks` with type `move`, the SKU and quantity, and the source and destination addresses. The server checks destination capacity, creates a `new` task and includes its quantity in incoming reservations. The units are still in the source cell.
2. A client submits `POST /tasks/{task_id}/confirm`. The server opens a SQLite transaction, checks the task status, quantity and any supplied codes, debits the source and credits the destination. It marks the task `done` and appends one journal entry in that same transaction.
3. The reply contains both affected cells. Other clients see the new stock when they refresh. A repeated confirmation returns `already_done` and leaves stock unchanged.

## Dataset and refresh

On first launch the server loads `server/seed.json`. The bundled warehouse has 40 cells across two zones, 100 products and initial stock for 60 SKUs. Each `stock` row records the quantity of one product at one address. The `tasks` table tracks tasks and `log` records completed operations.

Importing or resetting a warehouse changes its `reset_token`. A client caching warehouse data should reload the map, catalogue, tasks and journal when this token changes. For subsequent map requests, retain the `ETag` from `GET /state` and send it back in `If-None-Match`.

```{toctree}
:maxdepth: 1

api
testing
```
