# Smart Water Consumption Monitoring System

A lightweight desktop application built with Python and Tkinter for recording household water consumption, analyzing usage trends, and identifying excessive daily usage.

## Features

- Record daily water consumption for each household
- Store records in a CSV file
- Display all consumption records in a table
- Calculate total, average, and latest usage for a household
- Detect increasing, decreasing, or stable usage trends
- Flag usage above 500 liters per day as excessive
- Display warning and success alerts through the GUI

## Technologies Used

- **Python 3**
- **Tkinter** for the graphical user interface
- **CSV** for local data storage

## Requirements

- Windows with Python 3 installed
- Tkinter, included with most standard Python installations

To verify that Tkinter is available:

```powershell
py -c "import tkinter; print('Tkinter is available')"
```

## Installation

1. Clone or download the repository:

   ```powershell
   git clone https://github.com/anish-rik/Smart-Water-Consumption-Monitoring-System.git
   ```

2. Open a terminal in the project directory:

   ```powershell
   cd "C:\ASUS-TUF-ANISH\T U F\BIT.code\Smart-Water-Consumption-Monitoring-System_PP"
   ```

3. No third-party Python packages are required.

## Running the Application

Open a GUI window without keeping a terminal window open:

```powershell
pyw Main.py
```

Alternatively, run it from a terminal:

```powershell
py Main.py
```

You can also open `Main.py` in VS Code and run it with the Python extension.

## How to Use

1. Enter a household ID, date in `DD-MM-YYYY` format, and water usage in liters.
2. Select **Save Record** to store the entry.
3. View saved entries in the **Consumption Logs** table.
4. Enter a household ID in **Usage Trend & Analytics**.
5. Select **Calculate Trend** to view the household's usage summary and trend.

Usage above **500 liters** per day is marked as `EXCESSIVE`; usage at or below the limit is marked as `NORMAL`.

## Data Storage

The application creates `water_data.csv` in the project directory if it does not already exist. The CSV file contains the following fields:

| Field | Description |
|---|---|
| Household_ID | Identifier for the household |
| Date | Consumption date in DD-MM-YYYY format |
| Liters | Water consumed in liters |
| Status | `NORMAL` or `EXCESSIVE` |

Example:

```csv
Household_ID,Date,Liters,Status
H101,01-12-2026,320.0,NORMAL
H102,01-12-2026,540.0,EXCESSIVE
```

> The application uses `water_data.csv` internally. If you have existing data in `Water_Data.csv`, rename or copy it to `water_data.csv` before running the application.

## Project Structure

```text
Smart-Water-Consumption-Monitoring-System/
|-- Main.py
|-- README.md
|-- LICENSE
|-- Water_Data.csv
|-- water_data.csv       # Created by the application when missing
```

## Main Components

- `init_csv()` - Creates the CSV file and header row when needed
- `add_record()` - Validates input, saves records, and checks the daily limit
- `load_records()` - Refreshes the consumption table
- `analyze_trend()` - Calculates usage totals, averages, and trends
- `root.mainloop()` - Starts the Tkinter application

## License

This project is licensed under the terms included in [LICENSE](LICENSE).
