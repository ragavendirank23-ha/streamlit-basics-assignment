import streamlit as st
import pandas as pd

# --- Task 1: Title and Subheader ---
st.title("Sales Summary Dashboard")
st.subheader("An interactive app for managers to view sales by category.")

# --- Task 1: Hardcoded Dataset ---
data = {
    "Product": ["Laptop", "Mouse", "Desk Chair", "Monitor", "Keyboard", "Notebook", "Pen"],
    "Category": ["Electronics", "Electronics", "Furniture", "Electronics", "Electronics", "Stationery", "Stationery"],
    "Sales": [1200, 25, 150, 300, 45, 10, 5]
}
df = pd.DataFrame(data)

# --- Task 2: Sidebar Filter ---
# Using st.sidebar to move the filter to the left panel
st.sidebar.header("Filter Options")
categories = df["Category"].unique()
selected_category = st.sidebar.selectbox("Select a Category", categories)

# Filter the dataframe based on selection
filtered_df = df[df["Category"] == selected_category]

# --- Task 2: Main Content Area ---
st.write(f"### Showing data for: {selected_category}")

# Display the filtered table
st.dataframe(filtered_df)

# Display a line chart of sales for the selected category
st.line_chart(filtered_df.set_index("Product")["Sales"])
