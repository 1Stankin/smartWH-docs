# Operator workspace

Use the desktop client to find stock, assign work to a storekeeper and check the resulting balances. Open **Главная** (Home). The connection indicator appears beside the greeting. Hover over it to check the server address. The dashboard lists occupied locations, new tasks and recent operations.

```{screenshot} ../../assets/screenshots/desktop/overview.png
:alt: Home page showing server status, stock totals and recent operations
```

Start in **Товары** (Products) when you know what item you need, or open **Карта склада** (Warehouse map) if you have a location address. **Задания** (Tasks) tracks assignments. **Журнал** (Log) records completed stock movements. The guides use the Russian labels shown in the application.

## Connect to the warehouse

1. Download [Smart Warehouse Desktop 1.0.0](https://github.com/1Stankin/smartWH-desktop/releases/tag/v1.0.0). Choose the installer or portable ZIP for Windows x64, or the AppImage or DEB package for Linux x86-64.
2. Open **Настройки → Адрес сервера** (Settings → Server address) and enter the URL supplied by your administrator without `/health`. If the server runs on this computer, use `http://127.0.0.1:8000`. For a new warehouse, see [server setup](../administration/index.md).
3. Save the URL and choose **Главная → Обновить** (Home → Refresh). Hover over the connection status to verify the server URL, then open the warehouse map.

## Sign in and invite employees

Use **HTTPS** in the release build when the server runs on another computer. If the server and client run on the same computer, you can use HTTP with `127.0.0.1`.

Sign in as an administrator under **Сотрудники → Войти** (Employees → Sign in) to create, cancel or delete tasks and [import warehouse data](../administration/index.md).

Choose **Добавить сотрудника** (Add employee) and show the QR code or share the one-time code with the storekeeper. Click **Обновить** (Refresh) after registration on Android. Open **Мой аккаунт** (My account) to check the login, role, server and session expiry or to sign out.

```{screenshot} ../../assets/screenshots/desktop/employees.png
:alt: Employees page showing the registered accounts

Employee accounts
```

```{toctree}
:maxdepth: 1

map-and-stock
tasks-and-log
```
