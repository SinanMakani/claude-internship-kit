"""Create an empty internship tracker workbook.

Usage:  python tools/new_tracker.py [path]      (default: applications/tracker.xlsx)

Sheets:
  Summary    - refresh date, counts by status/fit, "next up" list
  Roles      - one row per posting (dropdowns for status columns)
  Companies  - one row per company, with live counts from Roles

Needs openpyxl:  pip install openpyxl
"""

import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

MAX_ROWS = 1000  # rows that get dropdowns / formulas

ROLE_COLS = [
    ("Company", 18), ("Industry / field", 20), ("Role", 40), ("Apply", 15),
    ("Deadline / tag", 16), ("Company status", 14), ("Fit", 10),
    ("Preferred-location site", 12), ("Locations", 28), ("Why you fit", 45),
    ("Notes", 40), ("My status", 13), ("Date applied", 13), ("URL", 45),
]
COMPANY_COLS = [
    ("Company", 18), ("Industry / field", 20), ("Status", 13), ("Fit", 10),
    ("Preferred-location site", 12), ("Deadline / timing", 20),
    ("Roles listed", 11), ("Roles applied", 11), ("Careers page", 40),
    ("Locations", 30),
]

APPLY = "Open posting,Workday login,Other login,Email,Opens later"
COMPANY_STATUS = "Open,Closing soon,Opens later,Closed"
FIT = "Strong,Good,Stretch,Ineligible"
YES_NO = "Yes,No"
MY_STATUS = "Not started,Applied,Interviewing,Offer,Rejected,Skipped"

HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(bold=True, color="FFFFFF")


def header(ws, cols):
    for i, (name, width) in enumerate(cols, start=1):
        c = ws.cell(row=1, column=i, value=name)
        c.fill, c.font = HEADER_FILL, HEADER_FONT
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[c.column_letter].width = width
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = f"A1:{ws.cell(row=1, column=len(cols)).column_letter}{MAX_ROWS}"


def dropdown(ws, col, options):
    dv = DataValidation(type="list", formula1=f'"{options}"', allow_blank=True)
    dv.add(f"{col}2:{col}{MAX_ROWS}")
    ws.add_data_validation(dv)


def build(path: Path):
    wb = Workbook()

    # Summary
    s = wb.active
    s.title = "Summary"
    s["A1"] = "Internship tracker"
    s["A1"].font = Font(bold=True, size=16)
    s["A2"] = "Last refreshed:"
    s["B2"] = date.today()
    s["B2"].number_format = "mmm d, yyyy"
    s.column_dimensions["A"].width = 26
    s.column_dimensions["B"].width = 14
    row = 4
    for title, col, values in [
        ("My status", "L", MY_STATUS),
        ("Fit", "G", FIT),
        ("Company status", "F", COMPANY_STATUS),
    ]:
        s.cell(row=row, column=1, value=title).font = Font(bold=True)
        row += 1
        for v in values.split(","):
            s.cell(row=row, column=1, value=v)
            s.cell(row=row, column=2, value=f'=COUNTIF(Roles!${col}$2:${col}${MAX_ROWS},"{v}")')
            row += 1
        row += 1
    s.cell(row=row, column=1, value="Next up (Claude fills this on refresh)").font = Font(bold=True)

    # Roles
    r = wb.create_sheet("Roles")
    header(r, ROLE_COLS)
    dropdown(r, "D", APPLY)
    dropdown(r, "F", COMPANY_STATUS)
    dropdown(r, "G", FIT)
    dropdown(r, "H", YES_NO)
    dropdown(r, "L", MY_STATUS)
    dv = DataValidation(type="date", operator="greaterThan", formula1="DATE(2020,1,1)", allow_blank=True)
    dv.add(f"M2:M{MAX_ROWS}")
    r.add_data_validation(dv)
    for i in range(2, MAX_ROWS + 1):
        r.cell(row=i, column=13).number_format = "mmm d, yyyy"
        for col in (10, 11):
            r.cell(row=i, column=col).alignment = Alignment(wrap_text=True, vertical="top")
    rng = f"A2:N{MAX_ROWS}"
    for status, color in [("Applied", "DDEBF7"), ("Interviewing", "FFF2CC"),
                          ("Offer", "C6EFCE"), ("Rejected", "EDEDED"), ("Skipped", "EDEDED")]:
        r.conditional_formatting.add(
            rng, FormulaRule(formula=[f'$L2="{status}"'], fill=PatternFill("solid", fgColor=color)))

    # Companies
    c = wb.create_sheet("Companies")
    header(c, COMPANY_COLS)
    dropdown(c, "C", COMPANY_STATUS)
    dropdown(c, "D", FIT)
    dropdown(c, "E", YES_NO)
    for i in range(2, MAX_ROWS + 1):
        c.cell(row=i, column=7, value=f'=IF(A{i}="","",COUNTIF(Roles!$A$2:$A${MAX_ROWS},A{i}))')
        c.cell(row=i, column=8, value=(
            f'=IF(A{i}="","",COUNTIFS(Roles!$A$2:$A${MAX_ROWS},A{i},Roles!$L$2:$L${MAX_ROWS},"Applied")'
            f'+COUNTIFS(Roles!$A$2:$A${MAX_ROWS},A{i},Roles!$L$2:$L${MAX_ROWS},"Interviewing")'
            f'+COUNTIFS(Roles!$A$2:$A${MAX_ROWS},A{i},Roles!$L$2:$L${MAX_ROWS},"Offer")'
            f'+COUNTIFS(Roles!$A$2:$A${MAX_ROWS},A{i},Roles!$L$2:$L${MAX_ROWS},"Rejected"))'))

    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    print(f"Created {path}")


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "applications/tracker.xlsx")
    if target.exists():
        sys.exit(f"{target} already exists; not overwriting.")
    build(target)
