
import streamlit as st

MENU = {
    "Pizza": 150,
    "Burger": 80,
    "Sandwich": 100,
    "Cold Coffee": 60,
    "Lemon Juice": 40
}

def show_menu():

    st.header("Our Food Menu")

    for food, price in MENU.items():

        st.write(food, "- ₹", price)

        quantity = st.number_input(
            "Select quantity of " + food,
            min_value=0,
            max_value=10,
            value=0,
            key=food
        )

        if st.button("Add to Cart", key="button_" + food):

            if quantity > 0:

                st.session_state.cart[food] = (
                    st.session_state.cart.get(food, 0) + quantity
                )

                st.success(food + " added to cart!")

            else:
                st.warning("Please select quantity.")
