# Quick start

Run a temporary warehouse on your computer. Create a task in the desktop app, confirm it on Android, then check the result on the map.

## 1. Download version 1.0.0

| Component | Download |
| --- | --- |
| [Server](https://github.com/1Stankin/smartWH-backend/releases/tag/v1.0.0) | Extract `SmartWH-Backend-1.0.0.zip` and install Python 3.12. |
| [Desktop app](https://github.com/1Stankin/smartWH-desktop/releases/tag/v1.0.0) | Choose the installer or portable ZIP for Windows x64, or the AppImage or DEB package for Linux x86-64. |
| [Warehouse worker app](https://github.com/1Stankin/smartWH-android/releases/tag/v1.0.0) | Download the signed APK for Android 7.0 or later. Install Android SDK Platform-Tools on the computer for USB access. |

Use matching versions of all three components. If the phone has a debug build, [review the installation steps and save the server address](../storekeeper/index.md) before switching to the signed release.

## 2. Start a temporary warehouse

Open a terminal in the extracted folder containing the `server` directory. Run the commands for your operating system.

**Linux and macOS**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r server/requirements.txt
cd server
python start_demo.py
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r server\requirements.txt
cd server
..\.venv\Scripts\python.exe start_demo.py
```

Keep the terminal open. Visit `http://127.0.0.1:8010/health` and check for `{"ok":true,"service":"wms"}`. Stopping the demo server deletes its temporary database. See the [developer guide](../development/index.md) for a persistent warehouse.

## 3. Connect both apps

1. In the desktop app open **Настройки → Адрес сервера** (Settings → Server address). Save `http://127.0.0.1:8010`. The sample warehouse map contains 40 bins.
2. Connect the phone via USB, authorize debugging for your computer and run these commands in another terminal.

```bash
adb devices
adb reverse tcp:8010 tcp:8010
```

3. On the phone open **Настройки → Подключение** (Settings → Connection). Enter `http://127.0.0.1:8010/` and tap **Сохранить адрес** (Save address). Offline examples use a separate task list.
4. Open **Задания → Размещение** (Tasks → Putaway). Create [your first task](first-task.md) and compare the result on the phone and the desktop map.

## Troubleshooting

- Match both clients to the port printed by the server. Uvicorn defaults to `8000`. The demo script uses `8010`. Update the USB command if you change the port.
- Run `adb reverse` again after reconnecting the cable. Check the same `/health` path on the phone and tap **Повторить** (Retry).
- Use HTTPS for network sign-in. Local and USB connections support `127.0.0.1`. See [connections and accounts](../storekeeper/index.md).

```{toctree}
:maxdepth: 1

first-task
```
