import pandas as pd
import numpy as np

workbook_path = "data_history_final.xlsx"
intelligence_path = "master_operational_final_intelligence.csv"

print("🎯 Building End-to-End CFO Workplan Intelligence Framework...")

# 1. Load operational data
master_df = pd.read_csv(intelligence_path)

# Initialize kpi_df as an empty DataFrame to guarantee it is defined
kpi_df = pd.DataFrame()

try:
    xl = pd.ExcelFile(workbook_path)
    
    # Standardize names to find the closest match case-insensitively
    target_sheet = None
    for name in xl.sheet_names:
        if name.strip().upper() == "KPI SUMMARY":
            target_sheet = name
            break
            
    if target_sheet:
        kpi_df = pd.read_excel(workbook_path, sheet_name=target_sheet, header=1, dtype=str)
        kpi_df.columns = [str(col).strip().upper() for col in kpi_df.columns]
        kpi_df.dropna(subset=['KPI MEASURE'], inplace=True)
        print(f"✅ Integrated KPI metrics from matched sheet: '{target_sheet}'")
    else:
        print(f"⚠️ Could not find an exact match for 'KPI SUMMARY'. Available sheets are: {xl.sheet_names}")
except Exception as e:
    print(f"❌ Error loading KPI Summary sheet: {e}")

# 2. Advanced Mapping: Link Operational Tasks to Core KPIs
def map_tasks_to_kpis(task_text, comment_text):
    combined_text = (str(task_text) + " " + str(comment_text)).lower()
    
    if 'itax' in combined_text or 'etims' in combined_text:
        return 'iTax/eTIMS compliance %'
    elif 'runway' in combined_text or 'cash' in combined_text or 'forecast' in combined_text:
        return 'Cash runway (weeks)'
    elif 'audit' in combined_text or 'payment' in combined_text or 't13' in combined_text:
        return 'High-risk payment audit trail completeness %'
    elif 'board' in combined_text or 'memo' in combined_text:
        return 'Board pack on-time % + decision memos'
    elif 'automate' in combined_text or 'workflow' in combined_text:
        return 'Processes automated; hours reclaimed'
    elif 'payroll' in combined_text or 'salary' in combined_text:
        return 'July payroll salary scale implementation'
    elif 'donor' in combined_text or 'compliance' in combined_text:
        return 'Donor compliance issues (count)'
    else:
        return 'Other Core Governance/Support Work'

master_df['ALIGNED_KPI'] = master_df.apply(
    lambda r: map_tasks_to_kpis(r['KEY TASK TO BE UNDERTAKEN'], r['RAW_COMMENTS']), axis=1
)

# 3. Generate KPI Alignment Summary
print("\n📊 --- WORKLOAD CONCENTRATION BY EXECUTIVE KPI ---")
kpi_workload = master_df['ALIGNED_KPI'].value_counts()
print(kpi_workload)

# 4. Export the clean relational tables into an Analytics-Ready Excel Workbook
output_file = "CFO_Workplan_Intelligence_Final.xlsx"
with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    master_df.to_excel(writer, sheet_name="Operational_Workplan_Master", index=False)
    
    # Save the KPI sheet only if it was successfully extracted
    if not kpi_df.empty:
        kpi_df.to_excel(writer, sheet_name="Strategic_KPI_Summary", index=False)
    else:
        # Save a placeholder so the file structure is consistent
        pd.DataFrame(columns=['KPI MEASURE']).to_excel(writer, sheet_name="Strategic_KPI_Summary", index=False)

print(f"\n🏆 SUCCESS! The data pipeline is complete.")
print(f"💾 File saved to current workspace as: '{output_file}'")