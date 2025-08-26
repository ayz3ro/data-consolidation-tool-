from app.readers import read_google_sheet, read_excel, read_csv
from app.consolidator import generate_summary, save_report, consolidate_data
from app.logger import logger

def main():
    """
        The main function for loading data from different sources,
        combining it, and saving a summary report.
    """
    try:
        google_sheet_json = "credentials.json"
        google_sheet_name = "Table_name"
        google_worksheet_name = "Sheet 1"

        excel_file = "data.xlsx"
        excel_sheet = "Sheet 1"

        csv_file = "data.csv"

        df_gs = read_google_sheet(google_sheet_json, google_sheet_name, google_worksheet_name)
        df_excel = read_excel(excel_file, excel_sheet)
        df_csv = read_csv(csv_file)

        summary_list = [
            generate_summary(df_gs, "Google Sheets"),
            generate_summary(df_excel, "Excel"),
            generate_summary(df_csv, "CSV")
        ]

        df_combined = consolidate_data([df_gs, df_excel, df_csv])

        save_report(df_combined, summary_list)
        logger.info("Data consolidation completed successfully.")

    except Exception as e:
        logger.exception(f"An error occurred during data consolidation: {e}")


if __name__ == "__main__":
    main()