import csv
from pathlib import Path
from typing import Dict, Any, List

from src.steps.sheets_client import get_sheets_service


def _append_csv(csv_path: str, columns: List[str], row: Dict[str, Any], logger):
    Path("outputs").mkdir(exist_ok=True)
    p = Path(csv_path)

    file_exists = p.exists()
    with p.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        if not file_exists:
            writer.writeheader()
        writer.writerow({c: row.get(c, "") for c in columns})

    logger.info(f"CSV appended: {p} Columns={columns}")


def _append_sheets(profile: Dict[str, Any], worksheet_name: str, spreadsheet_id: str, values: List[Any], logger):
    service = get_sheets_service(profile)
    range_name = f"{worksheet_name}!A1"

    body = {"values": [values]}
    result = (
        service.spreadsheets()
        .values()
        .append(
            spreadsheetId=spreadsheet_id,
            range=range_name,
            valueInputOption="USER_ENTERED",
            insertDataOption="INSERT_ROWS",
            body=body,
        )
        .execute()
    )

    updates = result.get("updates", {})
    updated_range = updates.get("updatedRange", "unknown")
    logger.info(f"Sheets appended. updatedRange={updated_range}")


def run_output_step(context: Dict[str, Any], cfg: Dict[str, Any], logger):
    mode = (cfg.get("mode", "csv") or "csv").lower()

    row = context.get("data", {})
    if not isinstance(row, dict):
        raise ValueError("Output expects context['data'] to be a dict.")

    columns = cfg.get("columns")
    if not columns:
        columns = list(row.keys())

    if mode == "csv":
        csv_path = cfg.get("csv_path", "outputs/output.csv")
        _append_csv(csv_path=csv_path, columns=columns, row=row, logger=logger)
        return context

    if mode == "sheets":
        profile = context.get("profile") or {}
        google_cfg = profile.get("google") or {}

        spreadsheet_id = cfg.get("spreadsheet_id") or google_cfg.get("spreadsheet_id")
        worksheet_name = cfg.get("worksheet_name") or google_cfg.get("worksheet_name", "Sheet1")

        if not spreadsheet_id:
            raise ValueError("Missing spreadsheet_id. Put it in profile google.spreadsheet_id or output step config.")

        values = [row.get(c, "") for c in columns]
        _append_sheets(
            profile=profile,
            worksheet_name=worksheet_name,
            spreadsheet_id=spreadsheet_id,
            values=values,
            logger=logger,
        )
        return context

    raise ValueError(f"Unsupported output mode: {mode}. Use 'csv' or 'sheets'.")
