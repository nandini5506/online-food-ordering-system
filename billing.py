<<<<<<< HEAD

import streamlit as st

from menu import MENU
from database.database import save_order

def show_billing():

    st.header("🧾 Your Cart and Bill")

    cart = st.session_state.cart

    if len(cart) == 0:

        st.info("Your cart is empty.")

    else:

        total = 0

        for food, quantity in cart.items():

            price = MENU[food]

            amount = price * quantity

            st.write(food, "x", quantity, "=", amount)

            total = total + amount

        st.divider()

        st.subheader("Total Bill: ₹" + str(total))

        if st.button("Generate Bill"):

            for food, quantity in cart.items():

                price = MENU[food]

                save_order(
                    st.session_state.table,
                    food,
                    quantity,
                    price
                )

            st.success("Bill Generated Successfully!")

            st.write("Table:", st.session_state.table)
            st.write("Total Amount: ₹", total)
            st.write("Thank you for ordering!")

            st.session_state.cart = {}
=======

import streamlit as st

from menu import MENU
from database.database import save_order

def show_billing():

    st.header("🧾 Your Cart and Bill")

    cart = st.session_state.cart

    if len(cart) == 0:

        st.info("Your cart is empty.")

    else:

        total = 0

        for food, quantity in cart.items():

            price = MENU[food]

            amount = price * quantity

            st.write(food, "x", quantity, "=", amount)

            total = total + amount

        st.divider()

        st.subheader("Total Bill: ₹" + str(total))

        if st.button("Generate Bill"):

            for food, quantity in cart.items():

                price = MENU[food]

                save_order(
                    st.session_state.table,
                    food,
                    quantity,
                    price
                )

            st.success("Bill Generated Successfully!")

            st.write("Table:", st.session_state.table)
            st.write("Total Amount: ₹", total)
            st.write("Thank you for ordering!")

            st.session_state.cart = {}
>>>>>>> 422af8367034d12af9d002a44a9aa1fe52bbe9b9
