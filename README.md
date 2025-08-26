# Data Consolidation Tool

**Data Consolidation Tool** is a Python utility for loading data from multiple sources (Google Sheets, Excel, CSV), consolidating them into a single DataFrame, generating summary statistics, and saving the report in Excel.

---

## Features

- **Load data from Google Sheets** using a service account.  
- **Read data from Excel and CSV files.**  
- **Generate summary reports** for each source:  
  - Total rows  
  - Empty rows  
  - Unique rows  
  - Empty cells per column  
- **Consolidate data** from multiple sources with column alignment.  
- **Save consolidated report** in Excel with separate sheets: `Data` and `Summary`.  
- **Logging** of all key steps using Python’s `logging` module.

---

## Installation

1. **Clone the repository:**

```bash
git clone https://github.com/yourusername/data-consolidation-tool.git
cd data-consolidation-tool
```

2. **Install dependencies:**

```bash
pip install pandas gspread google-auth openpyxl
```

---

## Usage

1. Place your **Google service account JSON file** in the project directory.  
2. Configure the source files (Google Sheet name, Excel file, CSV file) in `main.py`.  
3. Run the script:

```bash
python main.py
```

4. The consolidated report will be saved as **сводный_отчет.xlsx** with separate sheets: `Data` and `Summary`.

---

## Logging

All processing steps are logged using the `data-consolidation-tool` logger. Logs include:  

- Number of rows loaded from each source  
- Data consolidation summary  
- Success or failure messages

---

## Contributing

Feel free to open issues or submit pull requests. Please follow **Python best practices** and keep functions **modular**.

---

## License

This project is licensed under the **MIT License**. See the LICENSE file for details.
