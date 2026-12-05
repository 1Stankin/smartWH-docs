# Smart Warehouse

The operator locates a product on the warehouse map and creates a task. The warehouse worker sees that task on their phone. Both apps read tasks and stock levels from the same warehouse.

:::{container} doc-routes

- [Set up Smart Warehouse](getting-started/index.md)
  Connect the desktop app and phone to one server and create your first task.
- [Walk through the demo](demo/index.md)
  Follow ten units of stock from putaway through picking.

:::

## Guides

- [For operators](operator/index.md) — use the desktop app to find stock, create tasks and review the operation log.
- [For warehouse workers](storekeeper/index.md) — find a task and read its product and location details on Android.
- [For developers](development/index.md) — explore the architecture, look up API endpoints and test warehouse operations.

```{figure} ../assets/screenshots/desktop/warehouse-map.png
:alt: The desktop warehouse map with a location selected and its current stock displayed.
:target: operator/map-and-stock/
```

```{toctree}
:hidden:
:maxdepth: 2

getting-started/index
operator/index
storekeeper/index
development/index
demo/index
```
