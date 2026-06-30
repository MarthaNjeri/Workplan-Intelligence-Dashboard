import pandas as pd
import numpy as np
import re

workbook_path = "data_history_final.xlsx"
monthly_sheets = ["Feb 2026", "March 2026", "April 2026", "May 2026", "June 2026"]
consolidated_operational_data = []

print("🚀 Initializing CFO Feature Extraction Engine...")

for sheet in monthly_sheets:
    try:
        df = pd.read_excel(workbook_path, sheet_name=sheet, header=1, dtype=str)
        df.columns = [str(col).strip().upper() for col in df.columns]
        df = df.loc[:, ~df.columns.str.contains('^UNNAMED')]
        df['SOURCE_SHEET'] = sheet
        consolidated_operational_data.append(df)
    except Exception as e:
        print(f"❌ Error loading sheet {sheet}: {e}")

if consolidated_operational_data:
    master_df = pd.concat(consolidated_operational_data, ignore_index=True, sort=False)
    
    # Consolidate raw comment data cleanly
    master_df['RAW_COMMENTS'] = master_df['COMMENTS/ ACTIONS'].fillna('')\
                                + master_df['COMMENTS'].fillna('')\
                                + master_df['COMMENTS / ACTIONS'].fillna('')
    master_df['RAW_COMMENTS'] = master_df['RAW_COMMENTS'].str.strip()
    
    # Drop rows without actual tasks logged
    master_df.dropna(subset=['DATE', 'KEY TASK TO BE UNDERTAKEN'], how='all', inplace=True)

    # 📊 FEATURE ENGINEERING LAYER
    
    # 1. Extract Template ID (e.g., 't13', 't14') using regex
    # Matches a 't' followed by one or more digits at word boundaries or before text
    master_df['TEMPLATE_CODE'] = master_df['RAW_COMMENTS'].str.extract(r'\b(t\d+)\b', flags=re.IGNORECASE)[0].str.upper()
    master_df['TEMPLATE_CODE'] = master_df['TEMPLATE_CODE'].fillna('NO_TEMPLATE')

    # 2. Extract Cadence Categorization
    def categorize_cadence(text):
        text = str(text).lower()
        if 'friday pm' in text:
            return 'Friday PM Cadence'
        elif 'weekly' in text:
            return 'Weekly Cadence'
        elif 'monthly' in text:
            return 'Monthly Cadence'
        elif 'itax' in text or 'etims' in text:
            return 'KRA Tax Compliance'
        elif text == '':
            return 'Unmapped/Ad-hoc'
        else:
            return 'Other Routine Operational'

    master_df['CADENCE_CATEGORY'] = master_df['RAW_COMMENTS'].apply(categorize_cadence)

    # 📈 PRINT SYSTEM ANALYSIS REPORTS
    print("\n📦 --- TOP TEMPLATES DRIVING CFO OPERATIONS ---")
    template_counts = master_df[master_df['TEMPLATE_CODE'] != 'NO_TEMPLATE']['TEMPLATE_CODE'].value_counts()
    print(template_counts.head(10))

    print("\n🕒 --- WORKLOAD DISTRIBUTION BY CADENCE CATEGORY ---")
    cadence_counts = master_df['CADENCE_CATEGORY'].value_counts()
    print(cadence_counts)

    # Save to dynamic analytical model file
    master_df.to_csv("master_operational_features.csv", index=False)
    print("\n💾 Analytical feature model saved to 'master_operational_features.csv'")

else:
    print("⚠️ Consolidation failed.")