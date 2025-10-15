"""
AI Ready Data - Databricks Apps Version
A simple Streamlit app optimized for deployment in Databricks Apps environment
"""

import streamlit as st
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="AI Ready Data",
    page_icon="🤖",
    layout="wide"
)

def main():
    """Main application"""

    # Header
    st.title("🤖 AI Ready Data")
    st.markdown("---")

    # Welcome section
    st.header("Welcome to AI Ready Data! 🚀")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        **AI Ready Data** is your gateway to intelligent data processing and analysis.

        ### Features:
        - 📊 **Data Exploration**: Discover insights from your datasets
        - 🤖 **AI-Powered Analytics**: Leverage machine learning for deeper insights
        - 📈 **Interactive Visualizations**: Beautiful charts and graphs
        - 🔄 **Real-time Processing**: Handle streaming data with ease
        - ☁️ **Cloud-Native**: Optimized for Databricks environment

        ### Getting Started:
        1. Upload your data files
        2. Explore data patterns and trends
        3. Apply AI models for predictions
        4. Generate insightful reports
        """)

        # Sample data preview
        st.subheader("📊 Sample Data Preview")

        # Create sample data
        sample_data = {
            'Date': pd.date_range('2024-01-01', periods=10, freq='D'),
            'Sales': [100, 120, 95, 150, 180, 160, 140, 200, 190, 210],
            'Customers': [25, 30, 22, 35, 40, 38, 32, 45, 42, 48],
            'Revenue': [2500, 3000, 2375, 3750, 4500, 4000, 3500, 5000, 4750, 5250]
        }

        df = pd.DataFrame(sample_data)
        st.dataframe(df, use_container_width=True)

    with col2:
        st.subheader("⚡ Quick Stats")

        # Display metrics
        total_sales = df['Sales'].sum()
        avg_revenue = df['Revenue'].mean()
        total_customers = df['Customers'].sum()

        st.metric("Total Sales", f"{total_sales:,}")
        st.metric("Average Revenue", f"${avg_revenue:,.0f}")
        st.metric("Total Customers", f"{total_customers:,}")

        st.markdown("---")

        # Current time
        st.write(f"**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        # Environment info
        st.subheader("🏗️ Environment")
        st.info("✅ Running in Databricks Apps")

        # Action buttons
        st.markdown("### Quick Actions")
        if st.button("🔍 Explore Data", type="primary", use_container_width=True):
            st.success("Data exploration mode activated!")

        if st.button("📊 Generate Report", use_container_width=True):
            st.info("Report generation started...")

        if st.button("🤖 Run AI Analysis", use_container_width=True):
            st.warning("AI analysis feature coming soon!")

if __name__ == "__main__":
    main()
