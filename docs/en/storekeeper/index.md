# Storekeeper workspace

Install the [signed SmartWH 1.0.0 APK](https://github.com/1Stankin/smartWH-android/releases/download/v1.0.0/SmartWH-Android-1.0.0.apk) on Android 7.0 or later. The [release page](https://github.com/1Stankin/smartWH-android/releases/tag/v1.0.0) includes a checksum. Use version 1.0.0 of the server and desktop client for a shared warehouse.

Android cannot install the release over a debug build because their signing keys differ. Before removing the debug app, note the server address and make sure you can sign in again. Removing the app clears the settings and saved session on that phone.

## Connect to a warehouse

On first launch, enter the shared server URL in **Настройки → Подключение** (Settings → Connection) and tap **Сохранить адрес** (Save address). **Посмотреть примеры заданий без сервера** opens local examples. Tasks from the desktop do not appear in that mode.

- For account access over the network, ask the administrator for an `https://` URL.
- For a [demo warehouse](../getting-started/index.md) started with `python start_demo.py`, enable USB debugging, connect the phone and authorize the computer. Run `adb reverse tcp:8010 tcp:8010` on the computer and enter `http://127.0.0.1:8010/` on the phone. If the server uses port `8000`, replace `8010` in both command arguments and in the URL.
- If the connection drops after reconnecting the cable, check `adb devices`, run the reverse command again and tap **Повторить** (Retry). Open the server URL with the path `/health` in the phone's browser and look for `"ok": true`.

## Identify the worker

A **guest** can view and confirm tasks. The journal records the operation without a worker name. To record your name, go to **Настройки → Учётная запись → Вход** (Settings → Account → Sign in) and enter your login and password.

To register, ask an administrator to issue an invitation in **Сотрудники** (Employees) on the desktop. Select **Регистрация → Сканировать QR с монитора** (Register → Scan QR from monitor) or enter the 12-character single-use code. Enter your name, login and a password of at least 10 characters, then tap **Зарегистрироваться** (Register). If the connection drops during registration, try signing in with those credentials first.

Changing the warehouse URL clears the local session. When a session expires, sign in again or explicitly choose **Продолжить как гость** (Continue as guest) before confirming.

## Open the queue

Open **Задания** (Tasks) and select **Размещение** (Putaway), **Перемещение** (Transfer) or **Отбор** (Pick). Swipe to switch modes. When the operator creates a task, tap the refresh icon to the right of **Очередь** (Queue) in the corresponding list.

The queue loads up to 50 tasks per page, newest first. A `+` beside the count means more tasks are available. Tap **Загрузить ещё задания** (Load more tasks) at the bottom. If loading fails, check the connection and tap **Повторить** (Retry).

Match the task number and status in the list. Tap the row to see the item, bin and planned quantity. A transfer shows both addresses as “source → destination”. Tap **Назад** (Back) to leave without confirming.

```{toctree}
:maxdepth: 1

operations
scanning-and-voice
```
