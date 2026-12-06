# Operator workspace

Use the desktop client to find stock, assign work to a storekeeper and check the resulting balances. Open **Главная** (Home). The connection indicator appears beside the greeting. Hover over it to check the server address. The dashboard lists occupied locations, new tasks and recent operations.

![Desktop dashboard showing the test warehouse and three completed operations](../../assets/screenshots/desktop/overview.png)

Start in **Товары** (Products) when you know what item you need, or open **Карта склада** (Warehouse map) if you have a location address. **Задания** (Tasks) tracks assignments. **Журнал** (Log) records completed stock movements. The guides use the Russian labels shown in the application.

## Connect to the warehouse

1. Download [Smart Warehouse Desktop 1.0.0](https://github.com/1Stankin/smartWH-desktop/releases/tag/v1.0.0). Choose the installer or portable ZIP for Windows x64, or the AppImage or DEB package for Linux x86-64.
2. Start the [matching server](https://github.com/1Stankin/smartWH-backend/releases/tag/v1.0.0). Open **Настройки → Адрес сервера** (Settings → Server address) and enter the base URL without `/health`. The client defaults to `http://127.0.0.1:8000`. For a temporary warehouse started with `python start_demo.py`, use `http://127.0.0.1:8010`.
3. Save the address and choose **Главная → Обновить** (Home → Refresh). Connect the phone to the same warehouse. With USB debugging enabled, run `adb reverse tcp:8010 tcp:8010` to use the same temporary warehouse URL on the phone. Repeat the command after reconnecting the cable.

## Sign in and invite employees

Remote sign-in requires **HTTPS**. HTTP sign-in works on a loopback address such as `127.0.0.1`. An HTTP URL with the computer’s Wi-Fi address cannot be used to send a password.

A demo warehouse allows task creation without signing in until the first administrator is configured. After that, use **Сотрудники → Войти** (Employees → Sign in) as an administrator to create, cancel or delete tasks and import datasets.

Choose **Добавить сотрудника** (Add employee) and show the QR code or share the one-time code with the storekeeper. Click **Обновить** (Refresh) after registration on Android. Open **Мой аккаунт** (My account) to check the login, role, server and session expiry or to sign out.

```{toctree}
:maxdepth: 1

map-and-stock
tasks-and-log
```
