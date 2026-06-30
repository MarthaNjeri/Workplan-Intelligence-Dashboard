# CFO Executive Workplan Intelligence Platform

An enterprise-grade data engineering and interactive analytics platform that transforms unstructured, multi-layered executive tracking workplans into structured, relational intelligence assets. This platform bridges the gap between high-level board metrics, tactical calendar rhythms, and daily operational execution.

## 📌 Problem Statement

Executive leaders, particularly Chief Financial Officers (CFOs), manage complex workloads distributed across strategic goals, strict corporate compliance schedules, and daily transactional approvals. However, tracking this workplan often relies on fragmented, manually updated spreadsheets characterized by:
* **Structural Isolation:** Data exists in siloed layers—strategic targets (`KPI SUMMARY`), fixed operational calendars (`CFO WEEKLY CADENCE`), and chronological log sheets (`Feb 2026 - June 2026`)—making cross-referencing impossible.
* **Layout Complexities:** Non-standardized formatting, including merged-and-centered title banners, subheader offsets, and comma-separated tool tags, breaks traditional tabular data parsers.
* **The "Ad-hoc Trap" Visibility Gap:** Without continuous consolidation, there is zero visibility into operational drift—meaning the organization cannot quantify how much executive capacity is consumed by reactive "ad-hoc fires" versus core strategic growth pillars.

## 💡 The Solution

This platform deploys an end-to-end Python data pipeline and a responsive Streamlit web interface to centralize execution tracking and automate strategic alignment audits.



### 1. Robust Data Engineering Pipeline
* **Multi-Sheet Extraction Engine (`consolidate_workplan.py`):** Dynamically traverses chronological worksheets, automatically bypasses multi-row merged header banners, cleans trailing whitespace variations, and aggregates disjointed tracking blocks into a unified 300+ row time-series data asset.
* **Exploded String Matching (`cross_reference_cadence.py`):** Tokenizes and unpacks comma-separated internal infrastructure template identifiers (e.g., `T13 Approval Workflow`, `T8 CFO Dashboard`) from the tactical calendar to resolve multi-template intersections.
* **Fuzzy NLP KPI Mapping (`complete_cfo_intelligence.py`):** Runs a localized phrase-containment script scanning task descriptions to map granular operational logs directly back to Board-level metrics (e.g., *Cash Runway*, *High-Risk Payment Audit Trails*, *iTax/eTIMS Compliance*).

### 2. Streamlit Interactive Dashboard (`app.py`)
Provides an intuitive, web-based analytics UI tailored for executive review:
* **High-Level Operational Guardrails:** Computes real-time executive velocity metrics, highlighting total portfolio volume and the exact percentage of capacity consumed by ad-hoc operational drift.
* **Interactive Drill-downs:** Allows stakeholders to instantly filter the entire portfolio timeline by individual reporting months.
* **Dynamic Visualizations:** Integrates responsive Plotly charts to break down workload concentrations by specific strategic board metrics and weekly cadence channels.

---

## 🛠️ Tech Stack & Architecture

* **IDE:** VS Code
* **Language:** Python 3.12+
* **Data Processing:** Pandas, NumPy, OpenPyXL
* **Interactive UI:** Streamlit
* **Data Visualization:** Plotly Express
* **Version Control:** Git & GitHub

---

## 🚀 Getting Started

### Prerequisites
Ensure you have the required dependencies installed:
```bash
pip install pandas numpy openpyxl streamlit plotly