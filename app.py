from history import show_history
import streamlit as st

from menu import show_menu
from billing import show_billing
from database.database import create_table

st.set_page_config(
    page_title="Food Ordering System",
    page_icon="😋")

# Create database table
create_table()

st.title("🍔 Food Ordering System")
st.write("Welcome to our Restaurant!")

if "cart" not in st.session_state:
    st.session_state.cart = {}

st.header("Select Your Table")

table_number = st.query_params.get("table", "1")

table_options = [
    "Table 1",
    "Table 2",
    "Table 3",
    "Table 4",
    "Table 5"
]

if table_number in ["1", "2", "3", "4", "5"]:
    default_table = int(table_number) - 1
else:
    default_table = 0

table = st.selectbox(
    "Choose your table",
    table_options,
    index=default_table
)

st.session_state.table = table

st.session_state.table = table

st.divider()

choice = st.radio(
    "Select Option",
    ["Menu", "Cart and Billing", "Order History"],
    horizontal=True
)

if choice == "Menu":
    show_menu()

elif choice == "Cart and Billing":
    show_billing()
elif choice == "Order History":
=======
from history import show_history
import streamlit as st

from menu import show_menu
from billing import show_billing
from database.database import create_table

st.set_page_config(page_title="Food Ordering System")

# Create database table
create_table()

st.title("🍔 Food Ordering System")
st.write("Welcome to our Restaurant!")

if "cart" not in st.session_state:
    st.session_state.cart = {}

st.header("Select Your Table")

table_number = st.query_params.get("table", "1")

table_options = [
    "Table 1",
    "Table 2",
    "Table 3",
    "Table 4",
    "Table 5"
]

if table_number in ["1", "2", "3", "4", "5"]:
    default_table = int(table_number) - 1
else:
    default_table = 0

table = st.selectbox(
    "Choose your table",
    table_options,
    index=default_table
)

st.session_state.table = table

st.session_state.table = table

st.divider()

choice = st.radio(
    "Select Option",
    ["Menu", "Cart and Billing", "Order History"],
    horizontal=True
)

if choice == "Menu":
    show_menu()

elif choice == "Cart and Billing":
    show_billing()
elif choice == "Order History":
>>>>>>> 422af8367034d12af9d002a44a9aa1fe52bbe9b9
    show_history()