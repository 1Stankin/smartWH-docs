# Test the build and warehouse workflow

## Backend

Use Python 3.12 with the dependencies in `server/requirements.txt`. Run the following commands from `smartWH-backend/server`. The unit tests cover JSON, CSV and ZIP validation, restoring the imported baseline on reset, and rolling back a failed import.

```bash
python -m unittest discover -p 'test_dataset*.py'
```

**The acceptance scenario starts by resetting the warehouse.** Start a dedicated server with a fresh database and the bundled dataset. In Bash:

```bash
test_warehouse_dir=$(mktemp -d)
WMS_DB="$test_warehouse_dir/warehouse.db" python -m uvicorn main:app --host 127.0.0.1 --port 8010
```

In a second terminal, open the same directory and activate the same Python environment. Check the address and run the scenario:

```bash
curl -fsS http://127.0.0.1:8010/health
WMS_BASE=http://127.0.0.1:8010 python scenario.py
```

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

Connect a device or start an emulator before running the second command. At revision `d8106a7`, the local JUnit test checks addition, and the instrumented test checks the application package name. Verify server connectivity separately: build with the test server's URL, create a task on the desktop, then open the list for that task type on the device. Match the ID, address and quantity shown in the task details. See [Quick start](../getting-started/index.md) for the connection procedure and an example task.
