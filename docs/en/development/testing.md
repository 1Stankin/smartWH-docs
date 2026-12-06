# Test the build and warehouse workflow

## Backend

Use Python 3.12 with the dependencies in `server/requirements.txt`. Run the following commands from `smartWH-backend/server`. The 38 backend tests in 1.0.0 cover JSON, CSV and ZIP validation, reset, import rollback, migrations, employee roles, lots, queue pagination and warehouse replacement.

```bash
python -m unittest discover -v
```

**The acceptance scenario resets the warehouse.** Start a dedicated server with a disposable database and the bundled dataset. The database is removed when the server stops.

```bash
python start_demo.py
```

In a second terminal, open the same directory and activate the same environment. Set the target explicitly to port 8010. Without `WMS_BASE`, the scenario uses port 8000. Run the following commands in Bash.

```bash
curl -fsS http://127.0.0.1:8010/health
WMS_BASE=http://127.0.0.1:8010 python scenario.py
```

In PowerShell, set `$env:WMS_BASE = 'http://127.0.0.1:8010'` before running `python scenario.py`. The scenario runs 92 checks, including TC-01 through TC-06.

Initially `SKU-0001` has no stock, and cells `A-1-1` and `A-1-2` are empty. After placing 10 units, transferring 4 and picking 3, the scenario checks the successive stock pairs **10/0**, **6/4** and **6/1**. It also checks rejection of an incorrect product barcode, repeated confirmation, map caching and journal filters. A failed check causes a nonzero exit code.

For a narrated sequence with API responses, run `WMS_BASE=http://127.0.0.1:8010 python demo_run.py` against the same disposable server. This script also resets the dataset.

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

The first command builds the debug APK and runs lint and 35 unit tests. Use a test device or emulator for the second command. Debug and release APKs can have different signatures. Use a separate device if the phone already has an installation with data you need to keep. On a physical phone, enter the dedicated test warehouse address under **Настройки → Подключение** (Settings → Connection) and grant camera and microphone access when prompted.

Follow the [demo walkthrough](../demo/index.md). Create the tasks on the desktop and confirm them on the phone. For a pick, check that an incorrect or unknown code produces an error and that a valid barcode appears under **Товар проверен** (Product verified) before confirmation. Verify the final stock of **6 / 1**, three journal entries and the spoken result for `A-1-1`. Also check that an unknown bin produces an error and that typing a known bin address returns the same stock.

## Test a warehouse replacement

1. Create a task in the disposable database. Record its `id` and `task_uid` and leave the card open.
2. Restart `start_demo.py` and create a different task with the same number in the new database. Submit a confirmation with the old `X-Task-Uid`. Expect `409 stale_task`. Without the header the server returns `428 task_uid_required`.
3. Check that the new task remains `new`, stock is unchanged and the journal is empty. Refresh the queue and verify that pages from the previous warehouse have disappeared.
