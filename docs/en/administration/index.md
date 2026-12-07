# Warehouse setup and staff access

Use one server per warehouse. It stores bins, products, stock, tasks and the operation log in SQLite. If the server is already running, [connect the apps](../getting-started/index.md) to it.

## Install the server

Download `SmartWH-Backend-1.0.0.zip` from the [release page](https://github.com/1Stankin/smartWH-backend/releases/tag/v1.0.0), extract the archive and install Python 3.12. Open a terminal in the folder containing the `server` directory.

**Linux and macOS**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r server/requirements.txt
cd server
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r server\requirements.txt
cd server
```

On Windows, replace `python` with `..\.venv\Scripts\python.exe` in the commands below.

## Create an administrator and start the warehouse

During initial setup, run this command from `server` and enter the same password twice. Use 10 to 256 characters.

```bash
python create_admin.py --login admin --name "Administrator"
```

A new database starts with examples from `seed.json`. The default database is `server/wms.db`. If you set `WMS_DB`, use the same absolute path when creating the administrator and each time you start the server.

For each start or restart, run only the following command from `server` in the same environment.

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Keep the process running. Open `http://127.0.0.1:8000/health` on this computer and look for `{"ok":true,"service":"wms"}`. The database retains your changes when the server stops.

## Restrict access

The command above accepts connections from this computer. For other devices, configure an HTTPS reverse proxy with a certificate trusted by the clients. Restrict access to devices on a trusted network and give staff the proxy URL.

**Guests can read and export warehouse data, scan codes and confirm tasks even after you create an administrator.** Restrict network access before importing live data. Once an administrator exists, only an administrator can create, cancel or delete tasks, import data or reset the warehouse.

## Import your products and bins

**Importing replaces all bins, products and stock and clears the tasks and operation log.** Accounts, invitations and sessions remain available. For an existing warehouse, pause work on tasks and back up the database first.

1. Prepare a JSON file matching `seed.json` or three UTF-8 CSV files with the headers from `server/data/`. Use `locations.csv` for bin addresses and capacity, `products.csv` for items and barcodes, and `inventory_initial.csv` for stock by bin. Preserve leading zeros in codes. Keep the three files together in a folder or ZIP archive. The request limit is 16 MiB.
2. In the desktop app, check the server address and sign in under **Сотрудники → Войти** (Employees → Sign in). Open **Настройки → Датасет → Загрузить датасет…** (Settings → Dataset → Import dataset). Select the JSON file, ZIP archive or any one CSV. The app finds the other two CSV files in the same folder.
3. Check the dataset name and confirm replacement. Compare the bin, product and unit counts with your source data. If validation fails, the existing warehouse remains intact. After a successful import, refresh the map and task queue on all devices.

## Invite warehouse workers

Under **Сотрудники → Добавить сотрудника** (Employees → Add employee), issue a separate QR code or its single-use text equivalent to each worker. It expires after 24 hours. Refresh the employee list after [registration on the phone](../storekeeper/index.md). Sessions last 12 hours. Workers must sign in before confirming a task for the log to record their identity.

## Back up the database

Make a full SQLite backup before upgrading or replacing data. If the `sqlite3` utility is installed, run the following command from `server` using the active database path and a new backup filename.

```bash
sqlite3 wms.db ".backup 'warehouse-backup.db'"
```

Run `sqlite3 warehouse-backup.db "PRAGMA integrity_check;"` on the copy and look for `ok`. Store the backup in a secure location with restricted access.

To transfer the catalogue and stock, choose **Настройки → Датасет → Выгрузить датасет…** (Settings → Dataset → Export dataset). The JSON contains bins, products and stock. Only the full backup includes tasks, the operation log and accounts.
