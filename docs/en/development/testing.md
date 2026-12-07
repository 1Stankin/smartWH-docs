# Building and testing

## Backend

Use Python 3.12 with the dependencies in `server/requirements.txt`. Run the following commands from `smartWH-backend/server`. The backend tests cover JSON, CSV and ZIP validation, reset, import rollback, migrations, employee roles, lots, queue pagination and warehouse replacement.

```bash
python -m unittest discover -v
```

**The `scenario.py` script resets the warehouse.** Start a dedicated server with a disposable database and the bundled dataset. The database is removed when the server stops.

```bash
python start_demo.py
```

In a second terminal, open the same directory and activate the same environment. Set the target explicitly to port 8010. Without `WMS_BASE`, the scenario uses port 8000. Run the following commands in Bash.

```bash
curl -fsS http://127.0.0.1:8010/health
WMS_BASE=http://127.0.0.1:8010 python scenario.py
```

In PowerShell, set `$env:WMS_BASE = 'http://127.0.0.1:8010'` before running `python scenario.py`. The script covers stock changes, barcode errors, duplicate confirmations, map caching and log filters. A failed check produces a nonzero exit code.

## Desktop

From `smartWH-desktop`, enable the build option for the test suite. Install the Qt Test module alongside Qt Widgets and Network. CTest runs the operator interface tests using the Qt `offscreen` platform and local HTTP test servers.

```bash
cmake -S . -B build-tests -DCMAKE_BUILD_TYPE=Release -DSMARTWH_BUILD_TESTS=ON
cmake --build build-tests --config Release --parallel
cmake -E chdir build-tests ctest -C Release --output-on-failure
```

The `operatorworkflowtest` suite covers the barcode requirement when picking, refreshing after a successful confirmation, and preserving the current warehouse after an import is rejected.

## Android

From `smartWH-android`, with JDK 21 and Android SDK 36.1:

```bash
./gradlew assembleDebug lintDebug testDebugUnitTest
./gradlew connectedDebugAndroidTest
```

The first command builds the debug APK and runs lint and unit tests. Use a test device or emulator for the second command. Debug and release APKs can have different signatures. Use a separate device if the phone already has an installation with data you need to keep. On a physical phone, enter the dedicated test warehouse address under **Настройки → Подключение** (Settings → Connection) and grant camera and microphone access when prompted.

On a physical device, test [scanning and voice input](../storekeeper/scanning-and-voice.md). Compare a spoken stock query with a manual lookup for the same bin.

### Sign in on a test warehouse

To test sign-in over HTTP, bind the server to `127.0.0.1`. Connect the desktop client directly and configure [USB port forwarding](../storekeeper/index.md) for the phone.

Android debug builds from source allow sign-in over HTTP to numeric private IPv4 addresses. To enable the same mode for a desktop test build, add the CMake option `-DSMARTWH_ALLOW_LAN_HTTP=ON`. HTTP sends passwords and tokens without encryption. Use a dedicated test account on an isolated trusted network. Set up [HTTPS](../administration/index.md) for regular access over the network.

## Test a warehouse replacement

1. Create a task in the disposable database. Record its `id` and `task_uid` and leave the card open.
2. Restart `start_demo.py` and create a different task with the same number in the new database. Submit a confirmation with the old `X-Task-Uid`. Expect `409 stale_task`. Without the header the server returns `428 task_uid_required`.
3. Check that the new task remains `new`, stock is unchanged and the journal is empty. Refresh the queue and verify that pages from the previous warehouse have disappeared.
