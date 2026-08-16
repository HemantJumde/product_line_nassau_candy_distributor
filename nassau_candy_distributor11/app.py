"""
Main Streamlit application entry point for Nassau Candy Distributor Profitability Analytics Suite.
Run with: streamlit run app.py
"""

import os
import sys
import streamlit as st

# Configure page metadata
st.set_page_config(
    page_title="Nassau Candy — Profitability & Margin Performance Analysis",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Ensure current directory is on sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.data_loader import load_raw_data
from src.cleaning import clean_and_validate_data
from src.factory_analysis import add_factory_info_to_df
from dashboard.components import inject_custom_css, render_sidebar_filters
from dashboard.page_overview import render_page_overview
from dashboard.page_product import render_page_product
from dashboard.page_division import render_page_division
from dashboard.page_cost_margin import render_page_cost_margin
from dashboard.page_pareto import render_page_pareto
from dashboard.page_factory import render_page_factory
from dashboard.page_recommendations import render_page_recommendations


@st.cache_data
def get_cleaned_data_and_audit():
    """Loads, cleans, and enriches dataset with factory metadata (cached)."""
    raw_df = load_raw_data()
    cleaned_df, quality_audit = clean_and_validate_data(raw_df)
    enriched_df = add_factory_info_to_df(cleaned_df)
    return enriched_df, quality_audit


def main():
    # Inject Custom CSS Theme
    inject_custom_css()
    
    # Load Data
    try:
        df, quality_audit = get_cleaned_data_and_audit()
    except Exception as e:
        st.error(f"❌ Error loading dataset: {str(e)}")
        st.info("Please verify that `data/nassau_candy.csv` exists in the project folder.")
        st.stop()
        
    # App Header Banner
    st.markdown("""
        <div style="background: linear-gradient(90deg, #0284c7 0%, #0369a1 100%); padding: 24px; border-radius: 12px; margin-bottom: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.3);">
            <h1 style="color: white; margin: 0; font-size: 2.2rem; font-weight: 700;">🍬 Nassau Candy Distributor</h1>
            <p style="color: #e0f2fe; margin: 4px 0 0 0; font-size: 1.1rem;">Product Line Profitability & Margin Performance Analysis Suite</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Render Sidebar Filters
    filtered_df, margin_threshold, search_query = render_sidebar_filters(df)
    
    # Navigation Tabs (Exactly 4 Tabs requested in Step 7)
    tab_product, tab_division, tab_cost, tab_pareto = st.tabs([
        "🍬 Product Profitability Overview",
        "🏢 Division Performance Dashboard",
        "🔍 Cost vs Margin Diagnostics",
        "📐 Profit Concentration Analysis"
    ])
    
    with tab_product:
        render_page_product(filtered_df, search_query, margin_threshold)
        
    with tab_division:
        render_page_division(filtered_df)
        
    with tab_cost:
        render_page_cost_margin(filtered_df, df, margin_threshold)
        
    with tab_pareto:
        render_page_pareto(filtered_df)



if __name__ == "__main__":
    main()
