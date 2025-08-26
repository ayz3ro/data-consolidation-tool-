from typing import List, Dict

import pandas as pd

from logger import logger


def generate_summary(df: pd.DataFrame, source_name: str) -> Dict[str, object]:
    """
        Creates a summary for a given DataFrame.

        Args:
            df (pd.DataFrame): Source data.
            source_name (str): Name of the data source.

        Returns:
            Dict[str, object]: Dictionary with statistics for rows and columns.
    """
    total_rows = len(df)
    empty_rows = df.isna().all(axis=1).sum()
    unique_rows = df.drop_duplicates().shape[0]
    empty_cells_per_column = df.isna().sum().to_dict()

    logger.info(f"Summary generated for source '{source_name}': "
                f"{total_rows} total, {empty_rows} empty, {unique_rows} unique rows")
    return {"Source": source_name, "Total Rows": total_rows, "Empty Rows": empty_rows, "Unique Rows": unique_rows,
        "Empty Cells Per Column": empty_cells_per_column}


def consolidate_data(df_list: List[pd.DataFrame]) -> pd.DataFrame:
    """
        Combines multiple DataFrames based on different columns.

        Args:
            df_list (List[pd.DataFrame]): List of DataFrames to combine.

        Returns:
            pd.DataFrame: Combined DataFrame without duplicates and completely empty rows.
    """
    all_columns = sorted({col for df in df_list for col in df.columns})
    df_aligned = [df.reindex(columns=all_columns) for df in df_list]

    df_combined = pd.concat(df_aligned, ignore_index=True)
    df_combined.drop_duplicates(inplace=True)
    df_combined.dropna(how='all', inplace=True)

    logger.info(f"Data combined: {len(df_combined)} rows, {len(df_combined.columns)} columns")
    return df_combined


def save_report(df: pd.DataFrame, summary_list: List[Dict[str, object]], file_path: str = "сводный_отчет.xlsx"):
    """
        Saves an Excel report with data and summary statistics.

        Args:
            df (pd.DataFrame): Combined data.
            summary_list (List[Dict[str, object]]): List of summaries by source.
            file_path (str, optional): Path to save the file. Defaults to "summary_report.xlsx".
    """
    with pd.ExcelWriter(file_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Data", index=False)

        df_summary = pd.DataFrame([{"Source": s["Source"], "Total Rows": s["Total Rows"], "Empty Rows": s["Empty Rows"],
            "Unique Rows": s["Unique Rows"], "Empty Cells Per Column": str(s["Empty Cells Per Column"])} for s in
            summary_list])
        df_summary.to_excel(writer, sheet_name="Summary", index=False)

    logger.info(f"Summary report saved: {file_path}")
