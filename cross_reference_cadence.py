import pandas as pd
import re

workbook_path = "data_history_final.xlsx"
features_path = "master_operational_features.csv"

print("🔄 Loading Consolidated Features and Tactical Cadence Layer...")
master_df = pd.read_csv(features_path)

try:
    # Use header=1 to bypass the top merged title "WEEKLY CFO CADENCE..."
    cadence_df = pd.read_excel(workbook_path, sheet_name="CFO WEEKLY CADENCE", header=1, dtype=str)
    cadence_df.columns = [str(col).strip().upper() for col in cadence_df.columns]
    print("✅ CFO Weekly Cadence sheet parsed successfully.")
except Exception as e:
    print(f"❌ Error loading Cadence sheet: {e}")

# --- EXPLODED STRING KEY MAPPING ---

# Create a clean lookup array of template-to-theme mappings
template_theme_map = []

for _, row in cadence_df.iterrows():
    theme = str(row.get('THEME', '')).strip()
    templates_raw = str(row.get('KEY TEMPLATES', '')).strip()
    
    if theme and templates_raw:
        # Extract all T-codes from the comma-separated text (e.g., ['T2', 'T13', 'T8'])
        found_codes = re.findall(r'(T\d+)', templates_raw, flags=re.IGNORECASE)
        for code in found_codes:
            template_theme_map.append({
                'CODE': code.upper(),
                'MAPPED_THEME': theme
            })

# Convert to a DataFrame and drop any duplicate mappings
mapping_df = pd.DataFrame(template_theme_map).drop_duplicates(subset=['CODE'])
template_to_theme_dict = dict(zip(mapping_df['CODE'], mapping_df['MAPPED_THEME']))

print(f"🎯 Successfully extracted {len(template_to_theme_dict)} distinct Template-to-Theme rules from Cadence.")

# --- THEME ENRICHMENT ENGINE ---

# 1. Start with the theme already written by the CFO on the monthly sheet
master_df['FINAL_THEME'] = master_df['THEME'].fillna('')

# 2. If the monthly sheet theme is blank, dynamically inject the theme based on the extracted T-Code
def assign_derived_theme(row):
    current_theme = str(row['FINAL_THEME']).strip()
    if current_theme == '' or current_theme.lower() == 'nan':
        t_code = str(row['TEMPLATE_CODE']).upper()
        return template_to_theme_dict.get(t_code, '🚨 Unmapped / Ad-hoc Operational Fire')
    return current_theme

master_df['FINAL_THEME'] = master_df.apply(assign_derived_theme, axis=1)

# Clean up any residual text inconsistencies
master_df['FINAL_THEME'] = master_df['FINAL_THEME'].replace('', '🚨 Unmapped / Ad-hoc Operational Fire')

# --- 📈 STRATEGIC EXECUTIVE REPORT ---
print("\n🎯 --- CFO STRATEGIC WORKLOAD DISTRIBUTION REPORT ---")
theme_counts = master_df['FINAL_THEME'].value_counts()
print(theme_counts)

# Save the final intelligent data pipeline model
master_df.to_csv("master_operational_final_intelligence.csv", index=False)
print("\n💾 Intelligence data model saved to 'master_operational_final_intelligence.csv'!")