import gspread
import pandas as pd
from google.oauth2.gdch_credentials import ServiceAccountCredentials

from logger import logger


def read_google_sheet(json_keyfile: str, spreadsheet_name: str, worksheet_name: str) -> pd.DataFrame:
    """
        Loads data from Google Sheets into a DataFrame.

        Args:
            json_keyfile (str): Path to the JSON file with the service account.
            spreadsheet_name (str): Name of the Google Sheets document.
            worksheet_name (str): Name of the sheet in the document.

        Returns:
            pd.DataFrame: Loaded data.
    """
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(json_keyfile, scope)
    client = gspread.authorize(creds)
    sheet = client.open(spreadsheet_name).worksheet(worksheet_name)
    data = sheet.get_all_records()
    df = pd.DataFrame(data)

    logger.info(f"{len(df)} rows loaded from Google Sheets: {spreadsheet_name} -> {worksheet_name}")
    return df


def read_excel(file_path: str, sheet_name: str = "Sheet1") -> pd.DataFrame:
    """
        Loads data from an Excel file into a DataFrame.

        Args:
            file_path (str): Path to the Excel file.
            sheet_name (str, optional): Name of the sheet. Defaults to "Sheet1".

        Returns:
            pd.DataFrame: Loaded data.
    """
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    logger.info(f"{len(df)} rows loaded from Excel: {file_path} -> {sheet_name}")
    return df


def read_csv(file_path: str) -> pd.DataFrame:
    """
        Loads data from a CSV file into a DataFrame.

        Args:
            file_path (str): Path to the CSV file.

        Returns:
            pd.DataFrame: Loaded data.
    """
    df = pd.read_csv(file_path)
    logger.info(f"{len(df)} rows loaded from CSV: {file_path}")
    return df
