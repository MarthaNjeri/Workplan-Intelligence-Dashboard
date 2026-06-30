import streamlit as pd
import streamlit as st
import pandas as pd
import plotly.express as px

# Set up page configuration for an executive dashboard look
st.set_page_config(
    page_title="CFO Executive Workplan Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- DATA LOADING LAYER ---
@st.cache_data
def load_data():
    file_path = "CFO_Workplan_Intelligence_Final.xlsx"
    # Load our engineered operational data table
    df_ops = pd.read_excel(file_path, sheet_name="Operational_Workplan_Master")
    # Load our strategic targets table
    df_kpi = pd.read_excel(file_path, sheet_name="Strategic_KPI_Summary")
    return df_ops, df_kpi

try:
    df_ops, df_kpi = load_data()
except Exception as e:
    st.error(f"❌ Error loading data asset workbook: {e}")
    st.stop()

# --- SIDEBAR FILTERS ---
st.sidebar.title("Executive Controls")
st.sidebar.markdown("Filter the workplan timeline and focus areas.")

# Month Filter (preserving the chronological order we built)
month_list = ["All Timeline"] + list(df_ops['SOURCE_SHEET'].unique())
selected_month = st.sidebar.selectbox("Select Reporting Month", month_list)

# Filter Dataset based on user selection
if selected_month != "All Timeline":
    filtered_df = df_ops[df_ops['SOURCE_SHEET'] == selected_month]
else:
    filtered_df = df_ops

# --- MAIN APP LAYOUT ---
st.title("📊 CFO Executive Workplan Intelligence")
st.markdown("### Strategic Alignment & Operational Velocity Analytics Platform")
st.write("---")

# 1. HIGH-LEVEL KPI METRIC CARDS
total_tasks = len(filtered_df)
unmapped_fires = len(filtered_df[filtered_df['CADENCE_CATEGORY'] == 'Unmapped/Ad-hoc'])
fire_rate = (unmapped_fires / total_tasks * 100) if total_tasks > 0 else 0

col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Total Portfolio Tasks Managed", value=total_tasks)
with col2:
    st.metric(label="Reactive / Ad-hoc Fires", value=unmapped_fires, delta=f"{fire_rate:.1f}% of total", delta_color="inverse")
with col3:
    unique_templates = filtered_df[filtered_df['TEMPLATE_CODE'] != 'NO_TEMPLATE']['TEMPLATE_CODE'].nunique()
    st.metric(label="Active Core System Templates Leveraged", value=unique_templates)

st.write("---")

# 2. DATA VISUALIZATION SPLIT CHANNELS
left_chart_col, right_chart_col = st.columns(2)

with left_chart_col:
    st.subheader("🎯 Workload Distribution by Strategic Board KPI")
    kpi_counts = filtered_df['ALIGNED_KPI'].value_counts().reset_index()
    kpi_counts.columns = ['Strategic KPI Measure', 'Task Count']
    
    fig_kpi = px.bar(
        kpi_counts, 
        y='Strategic KPI Measure', 
        x='Task Count', 
        orientation='h',
        color='Task Count',
        color_continuous_scale='Blues',
        text_auto=True
    )
    fig_kpi.update_layout(yaxis={'categoryorder':'total ascending'}, showlegend=False, margin=dict(l=20, r=20, t=10, b=10))
    st.plotly_chart(fig_kpi, use_container_width=True)

with right_chart_col:
    st.subheader("🕒 Workload Split by Operational Cadence Channel")
    cadence_counts = filtered_df['CADENCE_CATEGORY'].value_counts().reset_index()
    cadence_counts.columns = ['Cadence Window', 'Task Count']
    
    fig_cadence = px.pie(
        cadence_counts, 
        names='Cadence Window', 
        values='Task Count',
        hole=0.4,
        color_discrete_sequence=px.colors.sequential.RdBu_r
    )
    fig_cadence.update_layout(margin=dict(l=20, r=20, t=10, b=10))
    st.plotly_chart(fig_cadence, use_container_width=True)

st.write("---")

# 3. GRANULAR LEDGER VIEW
st.subheader("📋 Detailed Task Drill-Down Ledger")
st.markdown("Search or explore specific task rows matching the filter options above.")

# Clean up dataframe columns for visual delivery
view_df = filtered_df[[
    'DATE', 'KEY RESPONSIBILITY', 'KEY TASK TO BE UNDERTAKEN', 
    'EXPECTED DELIVERABLES', 'TEMPLATE_CODE', 'CADENCE_CATEGORY', 'ALIGNED_KPI'
]]

st.dataframe(view_df, use_container_width=True, hide_index=True)