# Quick start

If your warehouse is already running, ask the administrator for the server URL and sign-in details or an invitation. For a new warehouse, start by [setting up the server and importing your data](../administration/index.md).

## Install your app

| Device | Download |
| --- | --- |
| Computer | [Smart Warehouse Desktop 1.0.0](https://github.com/1Stankin/smartWH-desktop/releases/tag/v1.0.0). Choose the EXE installer or portable ZIP for Windows x64, or the AppImage or DEB package for Linux x86-64. |
| Phone | [SmartWH 1.0.0 for Android 7.0 or later](https://github.com/1Stankin/smartWH-android/releases/tag/v1.0.0). Open the signed APK on the phone. If you have a debug build installed, [prepare for reinstallation](../storekeeper/index.md). |

Use matching versions of the server and apps. For network access, use the `https://` address supplied by your administrator. Enter the base URL without `/health` or `/docs`. The guides include the Russian labels shown in the apps.

## Connect to the warehouse

**On the computer**, open **Настройки → Адрес сервера** (Settings → Server address) and save the URL. If the server runs on this computer, the default is `http://127.0.0.1:8000`. Choose **Главная → Обновить** (Home → Refresh). To assign tasks, sign in as an administrator under **Сотрудники → Войти** (Employees → Sign in).

**On the phone**, open **Настройки → Подключение** (Settings → Connection), enter the URL and tap **Сохранить адрес** (Save address). Under **Настройки → Учётная запись** (Settings → Account), sign in or [register with an invitation](../storekeeper/index.md). Offline mode only shows local examples.

## Start working

- To receive goods, [create your first putaway task](first-task.md).
- To locate an item or assign a pick, open the [map and stock guide](../operator/map-and-stock.md).
- If you already have a task, open **Задания** (Tasks), select the operation type and [confirm the quantity handled](../storekeeper/operations.md).

## If tasks are missing

1. Open the server URL with `/health` appended in the device browser. If the response does not include `"ok": true`, check the warehouse network connection and server URL.
2. Make sure both apps use the same warehouse. On a phone, `127.0.0.1` points to the phone itself. For a local cable connection, [set up USB forwarding](../storekeeper/index.md).
3. Check the operation type and task number with the operator. Tap refresh beside **Очередь** (Queue). For older tasks, tap **Загрузить ещё задания** (Load more tasks).

```{toctree}
:maxdepth: 1

first-task
```
