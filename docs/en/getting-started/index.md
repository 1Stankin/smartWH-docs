# Quick start

The operator uses the desktop client, and the storekeeper opens tasks on Android. Connect both clients to the same Smart Warehouse server. At the end of this guide, you will be able to create a task on the computer and match its ID on the phone.

## What you need

- Copies of `smartWH-backend`, `smartWH-desktop` and `smartWH-android` in sibling directories. Access to the private repositories is provided by the `1Stankin` team.
- Python 3.12 for the server. To build the desktop client, use a C++17 compiler, CMake 3.16 or later and Qt 5.15+ or Qt 6 with the Widgets and Network modules.
- JDK 21, Android SDK 36.1 and either a running emulator or a phone connected over USB with debugging enabled. The minimum device version is Android 7.0 (API 24).

Download build dependencies before the presentation. Once installed, the clients communicate over the local network. Keep the server running throughout the demonstration.

## 1. Start a test warehouse

Run the commands for your system from `smartWH-backend`. Choose a new, dedicated file named `demo-wms.db` for the demo. On first startup, the server populates it from the bundled `server/seed.json`.

**Linux / macOS**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r server/requirements.txt
cd server
WMS_DB=demo-wms.db python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r server\requirements.txt
cd server
$env:WMS_DB = 'demo-wms.db'
..\.venv\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000
```

Open `http://127.0.0.1:8000/health` on the computer. A running server responds with `{"ok":true,"service":"wms"}`.

## 2. Connect the operator's desktop

Launch the installed desktop client. To build it from source on Linux, open a second terminal in `smartWH-desktop` and run:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
./build/smartWH-desktop
```

Open **Настройки → Адрес сервера** (Settings → Server address). On the server computer enter `http://127.0.0.1:8000`, save the settings and open the map. The bundled warehouse has 40 bins across zones A and B.

## 3. Connect Android to the same warehouse

Set the API address **when building the APK**. With the default settings the app displays a built-in list of sample tasks. Choose the address for your device:

| Android device | Server address for the APK |
| --- | --- |
| Standard Android Emulator on the server computer | `http://10.0.2.2:8000/` |
| Physical phone on the same Wi-Fi network as the computer | `http://192.168.1.20:8000/` — replace the example IP with the computer's address on that network |

Open `/health` on the device at the chosen address. If the phone cannot reach it, check the computer's IP, access to TCP port 8000 on the LAN and connectivity between the devices. On the phone, `127.0.0.1` points to the phone itself.

Build and install the app from `smartWH-android`. For the emulator, run:

```bash
./gradlew installDebug -PAPI_BASE_URL=http://10.0.2.2:8000/
```

Use `.\gradlew.bat` in Windows. For a physical phone, substitute the LAN address from the table, including the trailing `/`. Open **Задания → Размещение** (Tasks → Putaway). A fresh warehouse has an empty list until you create a task.

```{toctree}
:maxdepth: 1

first-task
```
