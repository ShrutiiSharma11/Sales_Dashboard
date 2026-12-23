# Sales Report (Power BI)

3-page Power BI project built from e-commerce sales, stock, pricing and expense data.

| Page | Covers |
|---|---|
| India Sales | Amazon India orders: sales, orders, category, state, size, status |
| International Sales | Monthly trend, customers, styles, sizes |
| Stock, Pricing & Costs | Inventory, MRP by platform, expenses, warehouse rates |

## Layout previews
Drawn from the same data and layout; not Power BI screenshots.

![India Sales](preview/page1.png)
![International Sales](preview/page2.png)
![Stock, Pricing and Costs](preview/page3.png)

## Open it
1. Use a recent Power BI Desktop (Windows).
2. Put this folder at `C:\SalesReport`.
3. Open `SalesReport.pbip`, then click **Home > Refresh**.
4. Folder somewhere else? **Home > Transform data > Edit parameters** and set `DataFolder` to the full path of the `data` folder.

If `.pbip` does not open, enable it under **File > Options > Preview features** (Power BI Project and enhanced report format).

## Data notes
- Net sales, orders and units exclude cancelled, returned, rejected, lost and damaged orders.
- State names are standardised (for example `RJ` and `Rajshthan` become `Rajasthan`).
- The international file repeats most of its rows in a second, column-shifted block; only the first block is used.
- `Nill` and `#VALUE!` prices are treated as blank.
