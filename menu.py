import streamlit as st #📖 Show food → 🔢 Pick quantity → 🔘 Press button → 🛒 Goes in cart
MENU = {
    "Pizza": 150,
    "Burger": 80,
    "Sandwich": 100,
    "Cold Coffee": 60,
    "Lemon Juice": 40
}#menu in dictionary
def show_menu():#function call kara
    st.header("Our Food Menu")#header file
    for food, price in MENU.items():
        st.write(food, "- ₹", price) #take each food and price, one by one, and show them.
        quantity = st.number_input(
            "Select quantity of " + food,
            min_value=0,
            max_value=10,
            value=0,
            key=food
        )
        if st.button("Add to Cart", key="button_" + food):#when the button is pressed, run the code inside.
            if quantity > 0:
                st.session_state.cart[food] = (
                    st.session_state.cart.get(food, 0) + quantity
                )
                st.success(food + " added to cart!")
            else:
                st.warning("Please select quantity.")
#check karegi cart ko