#!/usr/bin/env python3
"""
Trading Risk Calculator - Excel Generator
Creates an Excel file with trading risk management calculations
"""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

def create_risk_calculator():
    """Create an Excel workbook with trading risk calculator"""

    wb = Workbook()
    ws = wb.active
    ws.title = "Risk Calculator"

    # Define styles
    header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
    header_font = Font(bold=True, color="FFFFFF", size=12)
    input_fill = PatternFill(start_color="E7E6E6", end_color="E7E6E6", fill_type="solid")
    formula_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
    example_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

    bold_font = Font(bold=True, size=11)
    regular_font = Font(size=11)
    center_alignment = Alignment(horizontal="center", vertical="center")
    left_alignment = Alignment(horizontal="left", vertical="center")

    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    # Set column widths
    ws.column_dimensions['A'].width = 30
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 40

    # Title
    ws['A1'] = "TRADING RISK CALCULATOR"
    ws['A1'].font = Font(bold=True, size=16, color="4472C4")
    ws.merge_cells('A1:C1')
    ws['A1'].alignment = center_alignment

    # Add blank row
    current_row = 3

    # Header row
    ws[f'A{current_row}'] = "Field"
    ws[f'B{current_row}'] = "Value"
    ws[f'C{current_row}'] = "Formula / Description"

    for col in ['A', 'B', 'C']:
        cell = ws[f'{col}{current_row}']
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_alignment
        cell.border = thin_border

    current_row += 1

    # Input Fields
    # Account Size
    ws[f'A{current_row}'] = "Account Size"
    ws[f'B{current_row}'] = 50236  # Example value
    ws[f'C{current_row}'] = "Enter your current account balance"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = input_fill
    ws[f'B{current_row}'].font = Font(bold=True, size=11)
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    account_row = current_row
    current_row += 1

    # Risk Percentage (2%)
    ws[f'A{current_row}'] = "Risk (%)"
    ws[f'B{current_row}'] = 0.02  # 2%
    ws[f'C{current_row}'] = "Risk percentage (default: 2% = 0.02)"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = input_fill
    ws[f'B{current_row}'].number_format = '0.00%'
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    risk_pct_row = current_row
    current_row += 1

    # ATR
    ws[f'A{current_row}'] = "ATR (Average True Range)"
    ws[f'B{current_row}'] = 86  # Example value
    ws[f'C{current_row}'] = "Enter the ATR value for the currency pair"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = input_fill
    ws[f'B{current_row}'].font = Font(bold=True, size=11)
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    atr_row = current_row
    current_row += 1

    # Current Pair Price
    ws[f'A{current_row}'] = "Current Pair Price"
    ws[f'B{current_row}'] = 1.1707  # Example value
    ws[f'C{current_row}'] = "Enter the current price of the currency pair"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = input_fill
    ws[f'B{current_row}'].font = Font(bold=True, size=11)
    ws[f'B{current_row}'].number_format = '0.0000'
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    price_row = current_row
    current_row += 1

    # Add blank row
    current_row += 1

    # Calculated Fields Header
    ws[f'A{current_row}'] = "CALCULATED VALUES"
    ws[f'A{current_row}'].font = Font(bold=True, size=12, color="C00000")
    ws.merge_cells(f'A{current_row}:C{current_row}')
    ws[f'A{current_row}'].alignment = center_alignment
    current_row += 1

    # Risk Amount (Account × 2%)
    ws[f'A{current_row}'] = "Risk Amount (2%)"
    ws[f'B{current_row}'] = f'=B{account_row}*B{risk_pct_row}'
    ws[f'C{current_row}'] = f"Account size × Risk % (=B{account_row}*B{risk_pct_row})"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = formula_fill
    ws[f'B{current_row}'].number_format = '#,##0.00'
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    risk_amount_row = current_row
    current_row += 1

    # Stop-Loss Distance (ATR × 1.5)
    ws[f'A{current_row}'] = "Stop-Loss Distance (pips)"
    ws[f'B{current_row}'] = f'=B{atr_row}*1.5'
    ws[f'C{current_row}'] = f"ATR × 1.5 (=B{atr_row}*1.5)"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = formula_fill
    ws[f'B{current_row}'].number_format = '#,##0.00'
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    sl_distance_row = current_row
    current_row += 1

    # Stop-Loss Value (for price calculation)
    ws[f'A{current_row}'] = "Stop-Loss Value (decimal)"
    ws[f'B{current_row}'] = f'=B{sl_distance_row}/10000'
    ws[f'C{current_row}'] = f"Stop-loss distance converted to decimal (=B{sl_distance_row}/10000)"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = formula_fill
    ws[f'B{current_row}'].number_format = '0.0000'
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    sl_value_row = current_row
    current_row += 1

    # Stop-Loss Price
    ws[f'A{current_row}'] = "Stop-Loss Price"
    ws[f'B{current_row}'] = f'=B{price_row}-B{sl_value_row}'
    ws[f'C{current_row}'] = f"Current price − Stop-loss value (=B{price_row}-B{sl_value_row})"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = formula_fill
    ws[f'B{current_row}'].number_format = '0.0000'
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    sl_price_row = current_row
    current_row += 1

    # Pip Value / Position Size
    ws[f'A{current_row}'] = "Pip Value / Position Size"
    ws[f'B{current_row}'] = f'=B{risk_amount_row}/B{sl_distance_row}'
    ws[f'C{current_row}'] = f"Risk amount ÷ Stop-loss distance (=B{risk_amount_row}/B{sl_distance_row})"
    ws[f'A{current_row}'].font = bold_font
    ws[f'B{current_row}'].fill = formula_fill
    ws[f'B{current_row}'].number_format = '#,##0.00'
    for col in ['A', 'B', 'C']:
        ws[f'{col}{current_row}'].border = thin_border
    current_row += 1

    # Add blank rows
    current_row += 2

    # Instructions section
    ws[f'A{current_row}'] = "INSTRUCTIONS"
    ws[f'A{current_row}'].font = Font(bold=True, size=12, color="4472C4")
    ws.merge_cells(f'A{current_row}:C{current_row}')
    ws[f'A{current_row}'].alignment = center_alignment
    current_row += 1

    instructions = [
        "1. Enter your Account Size in the input field (currently shows example: 50,236)",
        "2. The Risk % is set to 2% by default (you can change this if needed)",
        "3. Enter the ATR (Average True Range) for your currency pair",
        "4. Enter the Current Pair Price",
        "5. All calculations will update automatically based on your inputs",
        "",
        "FORMULA BREAKDOWN:",
        "• Risk Amount = Account Size × Risk %",
        "• Stop-Loss Distance (pips) = ATR × 1.5",
        "• Stop-Loss Value = Stop-Loss Distance ÷ 10,000 (conversion to decimal)",
        "• Stop-Loss Price = Current Price − Stop-Loss Value",
        "• Pip Value / Position Size = Risk Amount ÷ Stop-Loss Distance"
    ]

    for instruction in instructions:
        ws[f'A{current_row}'] = instruction
        ws[f'A{current_row}'].font = regular_font
        ws.merge_cells(f'A{current_row}:C{current_row}')
        ws[f'A{current_row}'].alignment = left_alignment
        current_row += 1

    # Save the workbook
    filename = "Trading_Risk_Calculator.xlsx"
    wb.save(filename)
    print(f"✓ Excel file '{filename}' created successfully!")
    print(f"✓ Pre-filled with example values:")
    print(f"  - Account Size: 50,236")
    print(f"  - Risk: 2%")
    print(f"  - ATR: 86")
    print(f"  - Current Price: 1.1707")
    print(f"✓ All formulas are set up and ready to use!")
    return filename

if __name__ == "__main__":
    create_risk_calculator()
