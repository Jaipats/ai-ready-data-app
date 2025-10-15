"""
AI Ready Data - Databricks Apps Version
A simple Streamlit app optimized for deployment in Databricks Apps environment
"""

import streamlit as st
import pandas as pd
from datetime import datetime

# Databricks SQL imports
try:
    from databricks import sql
    from databricks.sdk import WorkspaceClient
    from databricks.sdk.core import Config
    DATABRICKS_SQL_AVAILABLE = True
except ImportError:
    DATABRICKS_SQL_AVAILABLE = False
    st.warning("⚠️ Databricks SQL client not available. SQL query functionality will be limited.")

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

    # SQL Query Section
    st.markdown("---")
    st.header("🔍 SQL Data Warehouse Explorer")

    if not DATABRICKS_SQL_AVAILABLE:
        st.error("❌ Databricks SQL client not available. Please install databricks-sql-connector.")
        st.info("Run: `pip install databricks-sql-connector`")
    else:
        sql_query_interface()

def sql_query_interface():
    """SQL Query interface for Databricks SQL Warehouse"""

    st.markdown("""
    Query your Databricks SQL Warehouse directly with custom SQL statements.
    Connect to your data warehouse and explore datasets interactively.
    """)

    # Connection configuration
    with st.expander("🔧 Connection Settings", expanded=False):
        col1, col2 = st.columns(2)

        with col1:
            server_hostname = st.text_input(
                "Server Hostname",
                placeholder="your-workspace.cloud.databricks.com",
                help="Your Databricks workspace URL"
            )
            http_path = st.text_input(
                "HTTP Path",
                placeholder="/sql/1.0/warehouses/your-warehouse-id",
                help="SQL warehouse HTTP path"
            )

        with col2:
            access_token = st.text_input(
                "Access Token",
                type="password",
                help="Databricks Personal Access Token"
            )
            catalog = st.text_input(
                "Catalog",
                value="main",
                help="Unity Catalog name"
            )

        test_connection = st.button("🔗 Test Connection", use_container_width=True)

        if test_connection and server_hostname and http_path and access_token:
            with st.spinner("Testing connection..."):
                try:
                    connection = sql.connect(
                        server_hostname=server_hostname,
                        http_path=http_path,
                        access_token=access_token
                    )
                    cursor = connection.cursor()
                    cursor.execute(f"USE CATALOG {catalog}")
                    cursor.close()
                    connection.close()
                    st.success("✅ Connection successful!")
                    st.session_state['db_config'] = {
                        'server_hostname': server_hostname,
                        'http_path': http_path,
                        'access_token': access_token,
                        'catalog': catalog
                    }
                except Exception as e:
                    st.error(f"❌ Connection failed: {str(e)}")

    # SQL Query input
    st.subheader("💻 SQL Query")

    # Pre-built query templates
    query_templates = {
        "Show Tables": f"SHOW TABLES IN {st.session_state.get('db_config', {}).get('catalog', 'main')}.default",
        "List Catalogs": "SHOW CATALOGS",
        "List Schemas": f"SHOW SCHEMAS IN {st.session_state.get('db_config', {}).get('catalog', 'main')}",
        "Sample Data": f"SELECT * FROM {st.session_state.get('db_config', {}).get('catalog', 'main')}.default.sample_table LIMIT 10",
        "Custom Query": ""
    }

    selected_template = st.selectbox(
        "Query Template:",
        options=list(query_templates.keys()),
        help="Choose a pre-built query or select 'Custom Query' to write your own"
    )

    # SQL Query textarea
    default_query = query_templates[selected_template] if selected_template != "Custom Query" else ""
    sql_query = st.text_area(
        "Enter your SQL query:",
        value=default_query,
        height=150,
        placeholder="SELECT * FROM catalog.schema.table LIMIT 100;",
        help="Enter a valid SQL query to execute against your Databricks SQL warehouse"
    )

    # Query execution
    col1, col2, col3 = st.columns([1, 1, 2])

    with col1:
        execute_query = st.button("🚀 Execute Query", type="primary", use_container_width=True)

    with col2:
        clear_results = st.button("🗑️ Clear Results", use_container_width=True)

    with col3:
        if 'query_result' in st.session_state:
            result_count = len(st.session_state['query_result']) if hasattr(st.session_state['query_result'], '__len__') else 0
            st.metric("Rows Returned", f"{result_count:,}")

    # Execute query
    if execute_query and sql_query.strip():
        if 'db_config' not in st.session_state:
            st.error("❌ Please configure and test your database connection first!")
        else:
            execute_sql_query(sql_query)

    # Clear results
    if clear_results:
        if 'query_result' in st.session_state:
            del st.session_state['query_result']
        if 'query_columns' in st.session_state:
            del st.session_state['query_columns']
        st.success("✅ Results cleared!")
        st.rerun()

    # Display results
    if 'query_result' in st.session_state and 'query_columns' in st.session_state:
        display_query_results()

def execute_sql_query(sql_query):
    """Execute SQL query against Databricks SQL Warehouse"""

    config = st.session_state['db_config']

    with st.spinner("Executing query..."):
        try:
            # Connect to Databricks SQL
            connection = sql.connect(
                server_hostname=config['server_hostname'],
                http_path=config['http_path'],
                access_token=config['access_token']
            )

            cursor = connection.cursor()

            # Set catalog
            cursor.execute(f"USE CATALOG {config['catalog']}")

            # Execute the query
            cursor.execute(sql_query)

            # Get column names
            if cursor.description:
                columns = [desc[0] for desc in cursor.description]
            else:
                columns = []

            # Fetch results
            results = cursor.fetchall()

            # Convert to list of lists for JSON serialization
            results_list = [list(row) for row in results]

            # Store in session state
            st.session_state['query_result'] = results_list
            st.session_state['query_columns'] = columns
            st.session_state['last_query'] = sql_query

            # Close connection
            cursor.close()
            connection.close()

            st.success(f"✅ Query executed successfully! Retrieved {len(results_list)} rows.")

        except Exception as e:
            st.error(f"❌ Query execution failed: {str(e)}")
            # Clear any partial results
            if 'query_result' in st.session_state:
                del st.session_state['query_result']
            if 'query_columns' in st.session_state:
                del st.session_state['query_columns']

def display_query_results():
    """Display SQL query results in a nice format"""

    results = st.session_state['query_result']
    columns = st.session_state['query_columns']

    if not results:
        st.info("ℹ️ Query returned no results.")
        return

    st.subheader("📊 Query Results")

    # Convert to DataFrame for better display
    df = pd.DataFrame(results, columns=columns)

    # Display info
    st.write(f"**Total Rows:** {len(df):,}")
    st.write(f"**Total Columns:** {len(df.columns)}")

    # Display the dataframe
    st.dataframe(df, use_container_width=True)

    # Additional options
    with st.expander("🔧 Data Analysis Tools"):
        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("📈 Show Statistics", use_container_width=True):
                show_dataframe_stats(df)

        with col2:
            if st.button("📥 Download CSV", use_container_width=True):
                download_csv(df)

        with col3:
            if st.button("📋 Copy to Clipboard", use_container_width=True):
                copy_to_clipboard(df)

    # Show last executed query
    if 'last_query' in st.session_state:
        with st.expander("💻 Executed Query"):
            st.code(st.session_state['last_query'], language='sql')

def show_dataframe_stats(df):
    """Show basic statistics for the dataframe"""
    st.subheader("📊 Data Statistics")

    # Basic info
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Rows", len(df))
    with col2:
        st.metric("Columns", len(df.columns))
    with col3:
        memory_usage = df.memory_usage(deep=True).sum()
        st.metric("Memory Usage", f"{memory_usage / 1024:.1f} KB")

    # Data types
    st.subheader("📋 Column Data Types")
    dtype_df = pd.DataFrame({
        'Column': df.columns,
        'Data Type': df.dtypes.astype(str),
        'Non-Null Count': df.count(),
        'Null Count': df.isnull().sum()
    })
    st.dataframe(dtype_df, use_container_width=True)

    # Numeric statistics
    numeric_cols = df.select_dtypes(include=['number']).columns
    if len(numeric_cols) > 0:
        st.subheader("🔢 Numeric Column Statistics")
        st.dataframe(df[numeric_cols].describe(), use_container_width=True)

def download_csv(df):
    """Download dataframe as CSV"""
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name="query_results.csv",
        mime="text/csv",
        use_container_width=True
    )

def copy_to_clipboard(df):
    """Copy dataframe to clipboard (as CSV text)"""
    csv_text = df.to_csv(index=False)
    st.text_area(
        "📋 CSV Data (Copy to clipboard):",
        value=csv_text,
        height=200,
        help="Select all text and copy to use elsewhere"
    )

if __name__ == "__main__":
    main()
