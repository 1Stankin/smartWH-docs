# Your first task across two devices

Start with [both clients connected](index.md) and empty bins `A-1-1` and `A-1-2` in the bundled warehouse. This task puts away 10 units of `SKU-0001` («Вода питьевая», drinking water). It is also the first step of the [jury demonstration](../demo/index.md).

1. **On the desktop map**, select `A-1-1` and click **Разместить сюда** (Put away here). Select `SKU-0001`, enter `10` and click **Создать** (Create). Under **Задания** (Tasks), note the ID of the new row. The bin still contains 0 units until you confirm the task.
2. **On Android**, open **Задания → Размещение** (Tasks → Putaway). If that view is already open, switch to **Перемещение** (Transfer) and back to **Размещение**. The app reloads the list from the server. Open the matching task ID and check the bin `A-1-1`, quantity `10` and status **Новое** (New).
3. **On the desktop**, select the task in **Задания**, click **Подтвердить** (Confirm), check the actual quantity of `10` and confirm the operation. The task sheet in the current Android build supports viewing task details.
4. **Check both devices.** Open `A-1-1` on the map and click **Обновить** (Refresh) if needed. The bin contains 10 units and the journal has one new putaway entry. Reload Putaway on the phone by switching modes again. The same task ID now shows **Выполнено** (Done).

If the phone's browser can open `/health` but the app shows different tasks, check the `API_BASE_URL` used to build the APK. Rebuild and reinstall the app to change its server address.
