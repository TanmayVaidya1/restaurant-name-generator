import streamlit as st
import langchain_helper

st.title("Restaurant Name Generator")

cruisine = st.sidebar.selectbox("Select Cuisine Type", ["Italian", "Chinese", "Mexican", "Indian", "French"])



if cruisine :
   response = langchain_helper.generate_restaurant_name_and_items(cruisine)
   st.header(response['restaurant_name'])
   menu_items = response['menu_items'].split(',')
   st.write("**Menu Items**")
   for item in menu_items:
       st.write(f"- {item}")