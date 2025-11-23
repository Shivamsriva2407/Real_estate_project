import streamlit as st
import pickle

import pandas as pd
import numpy as np
import gzip

st.set_page_config(page_title="VIZ demo")

with open(r"D:\Python projects\Week 36_Capstone_project\Data_cleaning_and_feature_engineering_all_files\Price_predictor\df.pkl", "rb") as file:
    df = pickle.load(file)


# with open(r"D:\Python projects\Week 36_Capstone_project\Data_cleaning_and_feature_engineering_all_files\Price_predictor\pipeline2.pkl", "rb") as f_in:
#     pipeline = pickle.load(f_in)

    # Compress and save as gzip uncomment it on the first run to create the gzip file then comment it to directly use it in the project
# with gzip.open("pipeline2.pkl.gz", "wb") as f_out:
#     pickle.dump(pipeline, f_out, protocol=pickle.HIGHEST_PROTOCOL)

with gzip.open(r'D:\Python projects\Week 36_Capstone_project\Data_cleaning_and_feature_engineering_all_files\Price_predictor\pages\pipeline2.pkl.gz','rb') as f:
    pipeline = pickle.load(f)

    # st.dataframe(df)

    # st.text(pipeline)

st.header('Enter your inputs')
# property_type

property_type = st.selectbox('Property Type ',['flat','house'])

# sector
sector = st.selectbox('Sector',df['sector'].unique().tolist())

# bedroom
bedrooms = float(st.selectbox('Number of BedRoom',df['bedRoom'].sort_values().unique().tolist()))

# Bathroom
bathrooms = float(st.selectbox('Number of Bathrooms',df['bathroom'].sort_values().unique().tolist()))

# Balcony
balcony = st.selectbox('Number of Balconies',df['balcony'].sort_values().unique().tolist())

# Age possession
property_age = st.selectbox('Property Age',df['agePossession'].sort_values().unique().tolist())

# built-up area
built_up_area = float(st.number_input('Built up area'))

servent_room = float(st.selectbox('Servant Room',[0,1]))

# Store room
store_room = float(st.selectbox('Store_room',[0,1]))

furnishing_type = st.selectbox('Furnishing type',df['furnishing_type'].sort_values().unique().tolist())

luxury_category = st.selectbox('Luxury Category',df['balcony'].sort_values().unique().tolist())

floor_category = st.selectbox('Floor Category',df['floor_category'].sort_values().unique().tolist())

if st.button('Predict'):
    # form a data frame
    data = [[property_type,sector,bedrooms,bathrooms,balcony,property_age, built_up_area,
             servent_room,store_room,furnishing_type,luxury_category,floor_category]]
    columns = ['property_type','sector','bedRoom','bathroom','balcony',
               'agePossession','built_up_area','servant room','store room',
               'furnishing_type','luxury_category','floor_category']
    # convert to dataframe

    one_df = pd.DataFrame(data,columns=columns)

    # st.dataframe(one_df)
    # predict
    base_price = np.expm1(pipeline.predict(one_df))[0]
    # display
    low = base_price-0.22
    high = base_price+0.22

    st.text("The price of the house is between {} Cr and {} Cr".format(round(low,2),round(high,2)))