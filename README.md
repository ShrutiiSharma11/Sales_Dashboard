# Sales Dashboard (Power BI)

A 3-page interactive Power BI project (`.pbip`) analyzing e-commerce sales across India and international markets, along with inventory, platform pricing, expenses, and warehouse rate comparisons.

## Report Pages

| Page | Covers |
|---|---|
| **India Sales** | Amazon India orders: net sales, orders, units sold, category, state, size, and order status |
| **International Sales** | Monthly sales trend, top customers, styles, and size breakdown |
| **Stock, Pricing & Costs** | Inventory levels, average MRP by platform, expenses vs. received balance, and warehouse rates |

## Layout Previews

> Drawn from the same data and layout; not Power BI screenshots.

![India Sales](preview/page1.png)
![International Sales](preview/page2.png)
![Stock, Pricing and Costs](preview/page3.png)

## Datasets

All source datasets are stored as gzip-compressed CSV files in the `data/` folder and loaded via Power Query:

| Table | File | Description |
|---|---|---|
| `Amazon` | `data/Amazon.csv.gz` | Amazon India order lines (date, status, fulfilment, style, SKU, category, size, qty, amount, state, city, customer type) |
| `International` | `data/International.csv.gz` | International sales orders (date, customer, style, SKU, size, pieces, rate, amount) |
| `Inventory` | `data/Inventory.csv.gz` | Current stock by SKU, design, category, size, and color |
| `Pricing` | `data/Pricing.csv.gz` | Transfer price and MRP across platforms and periods |
| `Expense` | `data/Expense.csv.gz` | Expenses and received amounts by item |
| `Warehouse` | `data/Warehouse.csv.gz` | Service rate comparison between Shiprocket and INCREFF |

## Key Measures (DAX)

- **Amazon India:** `Net Sales`, `Orders`, `Units Sold`, `Avg Order Value`, `Cancel Rate`, `Order Lines`
- **International:** `Intl Sales`, `Intl Pieces`, `Intl Customers`, `Intl Avg Price`
- **Inventory:** `Stock Units`, `SKUs In Stock`
- **Pricing:** `Avg MRP`
- **Expenses:** `Total Expense`, `Total Received`, `Balance`

## How to Open Locally

1. Install a recent version of **Power BI Desktop** (Windows).
2. Clone this repository:
   ```bash
   git clone https://github.com/ShrutiiSharma11/Sales_Dashboard.git
   ```
3. Place or rename the folder to `C:\SalesReport` (the default `DataFolder` parameter points to `C:\SalesReport\data`).
4. Open `SalesReport.pbip`, then click **Home > Refresh**.
5. **Using a different folder path?** Go to **Home > Transform data > Edit parameters** and update `DataFolder` to the full path of your local `data` folder (for example, `C:\path\to\Sales_Dashboard\data`), then click **Apply changes**.

> If `.pbip` does not open, enable it under **File > Options > Preview features** (Power BI Project and enhanced report format).

## Project Structure

```text
Sales_Dashboard/
├── data/                        # Compressed CSV datasets (.csv.gz)
├── preview/                     # Dashboard page preview images
├── SalesReport.Report/          # Power BI enhanced report definition (PBIR)
├── SalesReport.SemanticModel/   # Tabular semantic model, Power Query & DAX (model.bim)
├── SalesReport.pbip             # Power BI Project entry file
├── .gitignore
└── README.md
```

## Data Notes

- Net sales, orders, and units exclude cancelled, returned, rejected, lost, and damaged orders (`StatusGroup` in `Cancelled`, `Returned / Lost`).
- Indian state names are standardized (for example, `RJ` and `Rajshthan` become `Rajasthan`).
- The international source file repeats most of its rows in a second, column-shifted block; only the first block is used.
- `Nill` and `#VALUE!` price entries are treated as blank.
