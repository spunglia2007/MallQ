import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MallQ!",
    page_icon="🛍️",
    layout="wide"
)

# -----------------------------
# Sample Product Database
# -----------------------------
products = pd.DataFrame([
    ["White Shirt", "Fashion Hub", "White", "Shirt", 1999, "M,L,XL", "2nd Floor"],
    ["White Shirt Premium", "Style Store", "White", "Shirt", 2499, "S,M,L", "1st Floor"],
    ["Black Shirt", "Fashion Hub", "Black", "Shirt", 1799, "M,L", "2nd Floor"],
    ["White Sneakers", "Sneaker World", "White", "Sneakers", 2499, "7,8,9,10", "Ground Floor"],
    ["Nike Sneakers", "Sports Zone", "White", "Sneakers", 3999, "8,9,10", "1st Floor"],
    ["Blue Jeans", "Denim Co", "Blue", "Jeans", 2199, "30,32,34", "2nd Floor"],
    ["Black Jeans", "Denim Co", "Black", "Jeans", 2399, "30,32,34", "2nd Floor"],
])

products.columns = [
    "Product",
    "Store",
    "Color",
    "Category",
    "Price",
    "Sizes",
    "Location"
]

offers = pd.DataFrame([
    ["Fashion Hub", "Flat 20% OFF on Shirts"],
    ["Sneaker World", "Buy 1 Get 1 at 50%"],
    ["Style Store", "Extra 10% Student Discount"],
    ["Sports Zone", "₹500 OFF above ₹3000"]
], columns=["Store", "Offer"])

# -----------------------------
# Header
# -----------------------------
st.title("🛍️ MallQ!")
st.subheader("Your Smart Mall Shopping Companion")

menu = st.sidebar.selectbox(
    "Choose Feature",
    [
        "Home",
        "Product Search",
        "Price Comparison",
        "Shopping Planner",
        "Offers",
        "Store Navigator",
        "Outfit Suggestions"
    ]
)

# -----------------------------
# Home
# -----------------------------
if menu == "Home":

    st.markdown("""
    ### Welcome to MallQ!

    Find products across mall stores instantly.

    ✔ Compare prices

    ✔ Check availability

    ✔ Discover offers

    ✔ Plan shopping by budget

    ✔ Get outfit suggestions

    ✔ Navigate stores easily
    """)

# -----------------------------
# Product Search
# -----------------------------
elif menu == "Product Search":

    st.header("🔍 Product Search")

    keyword = st.text_input("Search Product")

    color = st.selectbox(
        "Select Color",
        ["Any"] + list(products["Color"].unique())
    )

    if st.button("Search"):

        result = products.copy()

        if keyword:
            result = result[
                result["Product"].str.contains(
                    keyword,
                    case=False
                )
            ]

        if color != "Any":
            result = result[result["Color"] == color]

        st.dataframe(result)

# -----------------------------
# Price Comparison
# -----------------------------
elif menu == "Price Comparison":

    st.header("💰 Compare Prices")

    product_name = st.text_input(
        "Enter Product Name"
    )

    if st.button("Compare"):

        result = products[
            products["Product"].str.contains(
                product_name,
                case=False
            )
        ]

        if len(result) > 0:
            st.dataframe(
                result[
                    ["Product",
                     "Store",
                     "Price",
                     "Sizes"]
                ]
            )
        else:
            st.warning("No matching products found.")

# -----------------------------
# Shopping Planner
# -----------------------------
elif menu == "Shopping Planner":

    st.header("📝 Shopping Planner")

    desired_color = st.selectbox(
        "Preferred Color",
        products["Color"].unique()
    )

    category1 = st.selectbox(
        "Choose Clothing Item",
        products["Category"].unique()
    )

    category2 = st.selectbox(
        "Choose Second Item",
        products["Category"].unique()
    )

    budget = st.number_input(
        "Budget (₹)",
        min_value=1000,
        max_value=50000,
        value=5000
    )

    if st.button("Generate Plan"):

        item1 = products[
            (products["Category"] == category1) &
            (products["Color"] == desired_color)
        ]

        item2 = products[
            products["Category"] == category2
        ]

        suggestions = []

        for _, p1 in item1.iterrows():
            for _, p2 in item2.iterrows():

                total = p1["Price"] + p2["Price"]

                if total <= budget:
                    suggestions.append([
                        p1["Product"],
                        p2["Product"],
                        total
                    ])

        if suggestions:

            result = pd.DataFrame(
                suggestions,
                columns=[
                    "Item 1",
                    "Item 2",
                    "Total Cost"
                ]
            )

            st.success(
                f"Found {len(result)} combinations"
            )

            st.dataframe(result)

        else:
            st.error(
                "No combinations available within budget."
            )

# -----------------------------
# Offers
# -----------------------------
elif menu == "Offers":

    st.header("🔥 Ongoing Offers")

    st.dataframe(offers)

# -----------------------------
# Store Navigator
# -----------------------------
elif menu == "Store Navigator":

    st.header("🧭 Store Navigator")

    store = st.selectbox(
        "Choose Store",
        products["Store"].unique()
    )

    location = products[
        products["Store"] == store
    ]["Location"].iloc[0]

    st.success(
        f"{store} is located at {location}"
    )

# -----------------------------
# Outfit Suggestions
# -----------------------------
elif menu == "Outfit Suggestions":

    st.header("👔 AI Outfit Suggestions")

    st.write(
        "Upload a picture of your clothing item."
    )

    uploaded = st.file_uploader(
        "Upload Image",
        type=["jpg", "png", "jpeg"]
    )

    if uploaded:

        st.image(uploaded)

        st.success(
            "Suggested Match:"
        )

        st.markdown("""
        ### White Shirt Outfit

        👟 White Sneakers

        👖 Blue Jeans

        ⌚ Minimal Watch

        🎒 Black Backpack
        """)

        st.info(
            "Future Version: AI will analyze uploaded clothes and recommend matching items available inside the mall."
        )