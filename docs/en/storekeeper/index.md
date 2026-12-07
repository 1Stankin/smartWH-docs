# Storekeeper workspace

Install the [signed SmartWH 1.0.0 APK](https://github.com/1Stankin/smartWH-android/releases/download/v1.0.0/SmartWH-Android-1.0.0.apk) on Android 7.0 or later. The [release page](https://github.com/1Stankin/smartWH-android/releases/tag/v1.0.0) includes a checksum. Use version 1.0.0 of the server and desktop client for a shared warehouse.

Android cannot install the release over a debug build because their signing keys differ. Before removing the debug app, note the server address and make sure you can sign in again. Removing the app clears the settings and saved session on that phone.

## Connect to a warehouse

On first launch, the app opens **Настройки** (Settings). Under **Подключение** (Connection), enter the shared server URL and tap **Сохранить адрес** (Save address). The app then opens **Задания** (Tasks). **Посмотреть примеры заданий без сервера** opens local examples. Tasks from the desktop do not appear in that mode.

- For account access over the network, ask the administrator for an `https://` URL.
- If the connection fails, open the server URL with `/health` appended in the phone browser. Look for `"ok": true` and tap **Повторить** (Retry) in the app.

## Connect over USB

For a local server without network access, install Android SDK Platform-Tools on the computer. Enable USB debugging on the phone, connect the cable and authorize the computer. Run `adb devices` on the computer and check that the phone's status is `device`.

For a local server on port `8000`, run `adb reverse tcp:8000 tcp:8000` and save `http://127.0.0.1:8000/` on the phone. For another port, change both command arguments and the URL. Repeat the command after reconnecting the cable.

```{screenshot} ../../assets/screenshots/android/connection.png
:alt: Android settings with the server address field and Save address button
:width: 320px

Example server address for a USB connection
```

## Identify the worker

A **guest** can view and confirm tasks. The journal records the operation without a worker name. To record your name, go to **Настройки → Учётная запись → Вход** (Settings → Account → Sign in) and enter your login and password.

To register, ask an administrator to issue an invitation in **Сотрудники** (Employees) on the desktop. On the phone, open **Настройки → Учётная запись → Регистрация** (Settings → Account → Register). Tap **Сканировать QR с монитора** (Scan QR from monitor) or enter the 12-character single-use code. Enter your name, login and a password of at least 10 characters, then tap **Зарегистрироваться** (Register). If the connection drops during registration, try signing in with those credentials first.

Changing the warehouse URL clears the local session. When a session expires, sign in again or explicitly choose **Продолжить как гость** (Continue as guest) before confirming.

## Open the queue

Open **Задания** (Tasks) and select **Размещение** (Putaway), **Перемещение** (Transfer) or **Отбор** (Pick). Swipe to switch modes. When the operator creates a task, tap **Обновить** (Refresh) next to **Очередь** (Queue).

The queue loads up to 50 tasks per page, newest first. A `+` beside the count means more tasks are available. Tap **Загрузить ещё задания** (Load more tasks) at the bottom. If loading fails, check the connection and tap **Повторить** (Retry).

Match the task number and status in the list. Tap the row to see the item, bin and planned quantity. A transfer shows both addresses as “source → destination”. Tap **Назад** (Back) to leave without confirming.

```{screenshot} ../../assets/screenshots/android/task-queue.png
:alt: Android picking queue showing new, completed and cancelled tasks
:width: 320px

Picking queue
```

```{toctree}
:maxdepth: 1

operations
scanning-and-voice
```
