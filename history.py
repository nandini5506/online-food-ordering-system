import streamlit as st
import sqlite3

def show_history():

    st.header("📋 Order History")

    connection = sqlite3.connect("food.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM orders")

    orders = cursor.fetchall()

    connection.close()

    if len(orders) == 0:
        st.info("No orders found.")

    else:
        for order in orders:

            st.write("Order ID:", order[0])
            st.write("Table:", order[1])
            st.write("Food:", order[2])
            st.write("Quantity:", order[3])
            st.write("Price: ₹", order[4])
            st.write("Total: ₹", order[5])

            st.divider()