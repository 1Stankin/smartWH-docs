# Smart Warehouse

:::{container} home-intro

The operator creates tasks on the desktop and the warehouse worker sees them on Android. A shared server tracks stock at each location and records warehouse operations.

:::

::::{container} home-routes

:::{container} home-card home-start

[Quick start](getting-started/index.md)

Connect both apps to the test warehouse and create your first task.

:::

:::{container} home-card home-operator

[For operators](operator/index.md)

Find an item, create a task and check stock on the map.

:::

:::{container} home-card home-worker

[For warehouse workers](storekeeper/index.md)

Open a task on your phone and check its product and location.

:::

:::{container} home-card home-dev

[For developers](development/index.md)

Explore the architecture, HTTP API and warehouse operation checks.

:::

::::

::::{container} home-panels

:::{container} home-map

```{rubric} Warehouse map
:heading-level: 2
```

Select a location to see which product it holds and how many units are available.

```{figure} ../assets/screenshots/desktop/warehouse-map.png
:alt: The desktop app showing the stock at the selected location. Open the warehouse map guide.
:target: operator/map-and-stock/
```

[Find an item on the map](operator/map-and-stock.md)

:::

:::{container} home-demo

```{rubric} Demonstration
:heading-level: 2
```

See how three warehouse operations change the stock of bottled water at two locations.

| Operation | A-1-1 | A-1-2 |
| :--- | ---: | ---: |
| Put away 10 | 10 | 0 |
| Transfer 4 | 6 | 4 |
| Pick 3 | 6 | 1 |

[Watch the demonstration](demo/index.md)

:::

::::

```{toctree}
:hidden:
:maxdepth: 2

getting-started/index
operator/index
storekeeper/index
development/index
demo/index
```
