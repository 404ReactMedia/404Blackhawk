#!/usr/bin/env python3
"""
Script to create a comprehensive Forex Trading Log Excel file
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.datavalidation import DataValidation
from datetime import datetime

def create_forex_trading_log():
    """Create a comprehensive Forex trading log Excel file"""

    wb = Workbook()

    # Remove default sheet and create our sheets
    wb.remove(wb.active)
    trades_sheet = wb.create_sheet("Trades", 0)
    summary_sheet = wb.create_sheet("Summary", 1)

    # ==================== TRADES SHEET ====================

    # Define column headers
    headers = [
        "Trade ID",
        "Trade Date",
        "Currency Pair",
        "Position Type",
        "Trade Size / Lot Size",
        "Buy Price (Entry)",
        "Take Profit",
        "Stop Loss",
        "Close Price (Exit)",
        "Result",
        "Profit/Loss Amount",
        "Trade Duration (hrs)",
        "Reason/Setup",
        "Comments/Notes",
        "Risk/Reward Ratio",
        "Broker Used",
        "Leverage Used",
        "Account Balance Before",
        "Account Balance After",
        "Screenshot/Chart Link",
        "Market News/Events",
        "Strategy Type",
        "Trade Status",
        "Tag/Category",
        "Market Session",
        "Account ID"
    ]

    # Write headers
    for col_num, header in enumerate(headers, 1):
        cell = trades_sheet.cell(row=1, column=col_num)
        cell.value = header
        cell.font = Font(bold=True, color="FFFFFF", size=11)
        cell.fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    # Set column widths
    column_widths = {
        'A': 10,  # Trade ID
        'B': 12,  # Trade Date
        'C': 14,  # Currency Pair
        'D': 13,  # Position Type
        'E': 16,  # Trade Size
        'F': 14,  # Buy Price
        'G': 12,  # Take Profit
        'H': 12,  # Stop Loss
        'I': 14,  # Close Price
        'J': 12,  # Result
        'K': 16,  # Profit/Loss Amount
        'L': 16,  # Trade Duration
        'M': 25,  # Reason/Setup
        'N': 25,  # Comments/Notes
        'O': 16,  # Risk/Reward Ratio
        'P': 14,  # Broker Used
        'Q': 13,  # Leverage Used
        'R': 18,  # Account Balance Before
        'S': 18,  # Account Balance After
        'T': 20,  # Screenshot/Chart Link
        'U': 20,  # Market News/Events
        'V': 15,  # Strategy Type
        'W': 13,  # Trade Status
        'X': 18,  # Tag/Category
        'Y': 14,  # Market Session
        'Z': 12,  # Account ID
    }

    for col, width in column_widths.items():
        trades_sheet.column_dimensions[col].width = width

    # Freeze the header row
    trades_sheet.freeze_panes = "A2"

    # Add sample data (2 rows) to demonstrate the structure
    sample_data = [
        [
            1,
            datetime(2025, 11, 17),
            "EUR/USD",
            "Buy",
            0.1,
            1.0550,
            1.0600,
            1.0520,
            1.0585,
            "Win",
            35.00,
            4.5,
            "Strong support level bounce with bullish divergence",
            "Clean entry, followed the plan perfectly",
            2.0,
            "IC Markets",
            "1:100",
            5000.00,
            5035.00,
            "",
            "No major news",
            "Day Trading",
            "Closed",
            "A+ Setup",
            "London",
            "ACC-001"
        ],
        [
            2,
            datetime(2025, 11, 16),
            "GBP/USD",
            "Sell",
            0.05,
            1.2650,
            1.2600,
            1.2680,
            1.2675,
            "Loss",
            -12.50,
            2.0,
            "Expected resistance break down",
            "Moved stop too tight, got stopped out before reversal",
            1.5,
            "IC Markets",
            "1:100",
            5000.00,
            4987.50,
            "",
            "UK Employment data",
            "Swing",
            "Closed",
            "Overtrade",
            "London",
            "ACC-001"
        ]
    ]

    for row_num, row_data in enumerate(sample_data, 2):
        for col_num, value in enumerate(row_data, 1):
            cell = trades_sheet.cell(row=row_num, column=col_num)
            cell.value = value

            # Format specific columns
            if col_num == 2:  # Trade Date
                cell.number_format = 'yyyy-mm-dd'
            elif col_num in [5, 6, 7, 8, 9, 11, 15, 17, 18, 19]:  # Numeric columns
                if col_num in [6, 7, 8, 9]:  # Price columns
                    cell.number_format = '0.00000'
                elif col_num in [11, 18, 19]:  # Money columns
                    cell.number_format = '$#,##0.00'
                elif col_num == 15:  # Risk/Reward
                    cell.number_format = '0.00'
                elif col_num == 5:  # Lot size
                    cell.number_format = '0.00'
            elif col_num == 12:  # Duration
                cell.number_format = '0.0'

    # Create Excel Table (starts from A1, ends at column Z and row 100 for future entries)
    table = Table(displayName="tblTrades", ref=f"A1:Z100")
    style = TableStyleInfo(
        name="TableStyleMedium9",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False
    )
    table.tableStyleInfo = style
    trades_sheet.add_table(table)

    # ==================== DATA VALIDATION ====================

    # Result dropdown (Win/Loss)
    result_dv = DataValidation(type="list", formula1='"Win,Loss"', allow_blank=True)
    result_dv.error = 'Please select Win or Loss'
    result_dv.errorTitle = 'Invalid Result'
    trades_sheet.add_data_validation(result_dv)
    result_dv.add(f'J2:J100')

    # Position Type dropdown (Buy/Sell)
    position_dv = DataValidation(type="list", formula1='"Buy,Sell"', allow_blank=True)
    position_dv.error = 'Please select Buy or Sell'
    position_dv.errorTitle = 'Invalid Position Type'
    trades_sheet.add_data_validation(position_dv)
    position_dv.add(f'D2:D100')

    # Trade Status dropdown
    status_dv = DataValidation(type="list", formula1='"Open,Closed,Pending"', allow_blank=True)
    status_dv.error = 'Please select Open, Closed, or Pending'
    status_dv.errorTitle = 'Invalid Trade Status'
    trades_sheet.add_data_validation(status_dv)
    status_dv.add(f'W2:W100')

    # Strategy Type dropdown
    strategy_dv = DataValidation(type="list", formula1='"Scalping,Day Trading,Swing,News,Position Trading"', allow_blank=True)
    strategy_dv.error = 'Please select a strategy type'
    strategy_dv.errorTitle = 'Invalid Strategy'
    trades_sheet.add_data_validation(strategy_dv)
    strategy_dv.add(f'V2:V100')

    # Market Session dropdown
    session_dv = DataValidation(type="list", formula1='"London,New York,Asia,Sydney"', allow_blank=True)
    session_dv.error = 'Please select a market session'
    session_dv.errorTitle = 'Invalid Session'
    trades_sheet.add_data_validation(session_dv)
    session_dv.add(f'Y2:Y100')

    # Tag/Category dropdown
    tag_dv = DataValidation(type="list", formula1='"A+ Setup,Overtrade,Revenge Trade,Perfect Execution,Impatient Entry,FOMO,Disciplined Trade"', allow_blank=True)
    tag_dv.error = 'Please select a tag/category'
    tag_dv.errorTitle = 'Invalid Tag'
    trades_sheet.add_data_validation(tag_dv)
    tag_dv.add(f'X2:X100')

    # ==================== CONDITIONAL FORMATTING ====================

    # Highlight Win trades in green (Result column)
    from openpyxl.formatting.rule import CellIsRule

    green_fill = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
    green_font = Font(color="006100")
    trades_sheet.conditional_formatting.add(
        'J2:J100',
        CellIsRule(operator='equal', formula=['"Win"'], fill=green_fill, font=green_font)
    )

    # Highlight Loss trades in red
    red_fill = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
    red_font = Font(color="9C0006")
    trades_sheet.conditional_formatting.add(
        'J2:J100',
        CellIsRule(operator='equal', formula=['"Loss"'], fill=red_fill, font=red_font)
    )

    # Highlight A+ Setup tags in blue
    blue_fill = PatternFill(start_color="DDEBF7", end_color="DDEBF7", fill_type="solid")
    blue_font = Font(color="1F4E78", bold=True)
    trades_sheet.conditional_formatting.add(
        'X2:X100',
        CellIsRule(operator='equal', formula=['"A+ Setup"'], fill=blue_fill, font=blue_font)
    )

    # Highlight Overtrade and Revenge Trade tags in orange
    orange_fill = PatternFill(start_color="FFE699", end_color="FFE699", fill_type="solid")
    orange_font = Font(color="9C5700")
    trades_sheet.conditional_formatting.add(
        'X2:X100',
        CellIsRule(operator='equal', formula=['"Overtrade"'], fill=orange_fill, font=orange_font)
    )
    trades_sheet.conditional_formatting.add(
        'X2:X100',
        CellIsRule(operator='equal', formula=['"Revenge Trade"'], fill=orange_fill, font=orange_font)
    )

    # Highlight positive P/L in green, negative in red
    trades_sheet.conditional_formatting.add(
        'K2:K100',
        CellIsRule(operator='greaterThan', formula=['0'], fill=green_fill, font=green_font)
    )
    trades_sheet.conditional_formatting.add(
        'K2:K100',
        CellIsRule(operator='lessThan', formula=['0'], fill=red_fill, font=red_font)
    )

    # ==================== SUMMARY SHEET ====================

    # Set up summary sheet layout
    summary_sheet.column_dimensions['A'].width = 35
    summary_sheet.column_dimensions['B'].width = 20
    summary_sheet.column_dimensions['C'].width = 20

    # Title
    summary_sheet['A1'] = "FOREX TRADING PERFORMANCE SUMMARY"
    summary_sheet['A1'].font = Font(bold=True, size=16, color="FFFFFF")
    summary_sheet['A1'].fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    summary_sheet['A1'].alignment = Alignment(horizontal="center", vertical="center")
    summary_sheet.merge_cells('A1:C1')

    # Add some spacing
    summary_sheet.row_dimensions[2].height = 5

    # Headers for metrics
    metrics_start_row = 3

    # Define metrics with formulas
    metrics = [
        ("OVERALL STATISTICS", "", ""),
        ("Total Number of Trades", '=COUNTA(tblTrades[Trade ID])', ""),
        ("Number of Winning Trades", '=COUNTIF(tblTrades[Result],"Win")', ""),
        ("Number of Losing Trades", '=COUNTIF(tblTrades[Result],"Loss")', ""),
        ("Win Rate (%)", '=IF(B4>0,(B5/B4)*100,0)', ""),
        ("", "", ""),
        ("PROFIT & LOSS ANALYSIS", "", ""),
        ("Total Profit/Loss", '=SUM(tblTrades[Profit/Loss Amount])', ""),
        ("Total Profit (Wins Only)", '=SUMIF(tblTrades[Result],"Win",tblTrades[Profit/Loss Amount])', ""),
        ("Total Loss (Losses Only)", '=SUMIF(tblTrades[Result],"Loss",tblTrades[Profit/Loss Amount])', ""),
        ("Average Profit per Win", '=IF(B5>0,B10/B5,0)', ""),
        ("Average Loss per Loss", '=IF(B6>0,B11/B6,0)', ""),
        ("Profit Factor", '=IF(ABS(B11)>0,B10/ABS(B11),0)', ""),
        ("", "", ""),
        ("RISK MANAGEMENT", "", ""),
        ("Average Risk/Reward Ratio", '=AVERAGEIF(tblTrades[Risk/Reward Ratio],">0")', ""),
        ("Largest Win", '=MAX(tblTrades[Profit/Loss Amount])', ""),
        ("Largest Loss", '=MIN(tblTrades[Profit/Loss Amount])', ""),
        ("", "", ""),
        ("ACCOUNT PERFORMANCE", "", ""),
        ("Starting Balance", '=INDEX(tblTrades[Account Balance Before],1)', ""),
        ("Current Balance", '=INDEX(tblTrades[Account Balance After],COUNTA(tblTrades[Trade ID]))', ""),
        ("Total Return", '=IF(B22>0,B23-B22,0)', ""),
        ("Return on Investment (%)", '=IF(B22>0,(B24/B22)*100,0)', ""),
    ]

    current_row = metrics_start_row
    for metric_name, formula, notes in metrics:
        summary_sheet[f'A{current_row}'] = metric_name

        if metric_name in ["OVERALL STATISTICS", "PROFIT & LOSS ANALYSIS", "RISK MANAGEMENT", "ACCOUNT PERFORMANCE"]:
            # Section header
            summary_sheet[f'A{current_row}'].font = Font(bold=True, size=12, color="FFFFFF")
            summary_sheet[f'A{current_row}'].fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            summary_sheet.merge_cells(f'A{current_row}:C{current_row}')
            summary_sheet[f'A{current_row}'].alignment = Alignment(horizontal="left", vertical="center")
        elif metric_name == "":
            # Empty row for spacing
            pass
        else:
            # Regular metric
            summary_sheet[f'A{current_row}'].font = Font(bold=True, size=11)
            summary_sheet[f'A{current_row}'].alignment = Alignment(horizontal="left", vertical="center")

            if formula:
                summary_sheet[f'B{current_row}'] = formula
                summary_sheet[f'B{current_row}'].alignment = Alignment(horizontal="right", vertical="center")

                # Format based on metric type
                if "%" in metric_name or "Rate" in metric_name:
                    summary_sheet[f'B{current_row}'].number_format = '0.00"%"'
                elif any(word in metric_name for word in ["Profit", "Loss", "Balance", "Return"]) and "Ratio" not in metric_name:
                    summary_sheet[f'B{current_row}'].number_format = '$#,##0.00'
                    # Color code profit/loss
                    if "Total Profit/Loss" in metric_name or "Total Return" in metric_name:
                        summary_sheet[f'B{current_row}'].font = Font(bold=True, size=11)
                elif "Factor" in metric_name or "Ratio" in metric_name:
                    summary_sheet[f'B{current_row}'].number_format = '0.00'
                else:
                    summary_sheet[f'B{current_row}'].number_format = '0.00'

        current_row += 1

    # Add conditional formatting for key metrics
    # Total Profit/Loss
    summary_sheet.conditional_formatting.add(
        'B9:B9',
        CellIsRule(operator='greaterThan', formula=['0'], fill=green_fill, font=green_font)
    )
    summary_sheet.conditional_formatting.add(
        'B9:B9',
        CellIsRule(operator='lessThan', formula=['0'], fill=red_fill, font=red_font)
    )

    # Win Rate color coding
    yellow_fill = PatternFill(start_color="FFEB9C", end_color="FFEB9C", fill_type="solid")
    summary_sheet.conditional_formatting.add(
        'B6:B6',
        CellIsRule(operator='greaterThan', formula=['50'], fill=green_fill, font=green_font)
    )
    summary_sheet.conditional_formatting.add(
        'B6:B6',
        CellIsRule(operator='lessThan', formula=['50'], fill=red_fill, font=red_font)
    )

    # Add strategy analysis section
    current_row += 2
    summary_sheet[f'A{current_row}'] = "STRATEGY BREAKDOWN"
    summary_sheet[f'A{current_row}'].font = Font(bold=True, size=12, color="FFFFFF")
    summary_sheet[f'A{current_row}'].fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    summary_sheet.merge_cells(f'A{current_row}:C{current_row}')
    summary_sheet[f'A{current_row}'].alignment = Alignment(horizontal="left", vertical="center")

    current_row += 1
    summary_sheet[f'A{current_row}'] = "Strategy"
    summary_sheet[f'B{current_row}'] = "# Trades"
    summary_sheet[f'C{current_row}'] = "Total P/L"
    for col in ['A', 'B', 'C']:
        summary_sheet[f'{col}{current_row}'].font = Font(bold=True)
        summary_sheet[f'{col}{current_row}'].fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
        summary_sheet[f'{col}{current_row}'].alignment = Alignment(horizontal="center", vertical="center")

    strategies = ["Scalping", "Day Trading", "Swing", "News", "Position Trading"]
    for strategy in strategies:
        current_row += 1
        summary_sheet[f'A{current_row}'] = strategy
        summary_sheet[f'B{current_row}'] = f'=COUNTIF(tblTrades[Strategy Type],"{strategy}")'
        summary_sheet[f'C{current_row}'] = f'=SUMIF(tblTrades[Strategy Type],"{strategy}",tblTrades[Profit/Loss Amount])'
        summary_sheet[f'C{current_row}'].number_format = '$#,##0.00'

        # Color code P/L
        summary_sheet.conditional_formatting.add(
            f'C{current_row}:C{current_row}',
            CellIsRule(operator='greaterThan', formula=['0'], fill=green_fill, font=green_font)
        )
        summary_sheet.conditional_formatting.add(
            f'C{current_row}:C{current_row}',
            CellIsRule(operator='lessThan', formula=['0'], fill=red_fill, font=red_font)
        )

    # Add instructions section
    current_row += 3
    summary_sheet[f'A{current_row}'] = "HOW TO USE THIS TRADING LOG"
    summary_sheet[f'A{current_row}'].font = Font(bold=True, size=12, color="FFFFFF")
    summary_sheet[f'A{current_row}'].fill = PatternFill(start_color="70AD47", end_color="70AD47", fill_type="solid")
    summary_sheet.merge_cells(f'A{current_row}:C{current_row}')

    instructions = [
        "",
        "1. Go to the 'Trades' sheet to log each trade",
        "2. Use the dropdown menus for consistent data entry",
        "3. Filter by 'Result' to review only Wins or Losses",
        "4. Filter by 'Strategy Type' to analyze strategy performance",
        "5. Filter by 'Tag/Category' to identify trading patterns",
        "6. This Summary sheet auto-updates with your trade data",
        "",
        "TIPS FOR REVIEWING LOSSES:",
        "• Filter Result = 'Loss'",
        "• Sort by Profit/Loss Amount to see biggest losses first",
        "• Review Reason/Setup and Comments/Notes columns",
        "• Check Tag/Category for patterns (Overtrade, FOMO, etc.)",
        "",
        "All formulas use structured table references and will",
        "automatically expand as you add more trades."
    ]

    for instruction in instructions:
        current_row += 1
        summary_sheet[f'A{current_row}'] = instruction
        summary_sheet.merge_cells(f'A{current_row}:C{current_row}')
        if instruction and instruction[0].isdigit():
            summary_sheet[f'A{current_row}'].font = Font(size=10)
        elif "TIPS" in instruction:
            summary_sheet[f'A{current_row}'].font = Font(bold=True, size=10)
        else:
            summary_sheet[f'A{current_row}'].font = Font(size=9, italic=True)

    # Save the workbook
    output_file = "/home/user/Financial-Dashboard/Forex_Trading_Log.xlsx"
    wb.save(output_file)
    print(f"✓ Forex Trading Log created successfully: {output_file}")

    return output_file

if __name__ == "__main__":
    create_forex_trading_log()
