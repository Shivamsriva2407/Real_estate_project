import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import StandardScaler
import re
st.set_page_config(page_title="Recommend Apartments")

with open('Datasets\location_df.pkl', 'rb') as file:
    location_df = pickle.load(file)

# unpacking the cosine similirties dataframe for the 3 recommender system
with open('Datasets/cosine_simi1.pkl', 'rb') as file1:
    cosine_simi1 = pickle.load(file1)

with open('Datasets/cosine_sim2.pkl', 'rb') as file2:
    cosine_sim2 = pickle.load(file2)

with open('Datasets/cosine_sim3.pkl', 'rb') as file3:
    cosine_sim3 = pickle.load(file3)

#
# location_df = pickle.load(open('Datasets/location_distance.pkl','rb'))
# cosine_simi1 = pickle.load(open('Datasets/cosine_sim1.pkl','rb'))
# cosine_sim2 = pickle.load(open('Datasets/cosine_sim2.pkl','rb'))
# cosine_sim3 = pickle.load(open('Datasets/cosine_sim3.pkl','rb'))

# normalising the location_df dataframe
scaler = StandardScaler()
location_df_normalized = pd.DataFrame(scaler.fit_transform(location_df), columns=location_df.columns,
                                      index=location_df.index)
# st.dataframe(location_df_normalized)
def recommend_properties_with_scores(property_name, top_n=5):
    cosine_sim_matrix = 0.5 * cosine_simi1 + 0.8 * cosine_sim2 + 1 * cosine_sim3
    # cosine_sim_matrix = cosine_sim3

    # Get the similarity scores for the property using its name as the index
    sim_scores = list(enumerate(cosine_sim_matrix[location_df_normalized.index.get_loc(property_name)]))
    # st.text(sim_scores)

    # Sort properties based on the similarity scores
    sorted_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    # st.text(sorted_scores)
    # Get the indices and scores of the top_n most similar properties

    top_indices = [i[0] for i in sorted_scores[1:top_n + 1]]
    top_scores = [i[1] for i in sorted_scores[1:top_n + 1]]

    # Retrieve the names of the top properties using the indices
    top_properties = location_df_normalized.index[top_indices].tolist()

    # Create a dataframe with the results
    recommendations_df = pd.DataFrame({
        'PropertyName': top_properties,
        'SimilarityScore': top_scores
    })

    return recommendations_df




# st.dataframe(df)
st.header('Select Location and Radius')
landmarks = st.selectbox('Select the Landmark', sorted(location_df.columns.to_list()))
rad = st.number_input(label='Enter the Distance(Kms)', min_value=0.00, max_value=54000.00, value=0.00,
                           format='%.2f', placeholder='Distance value')

rad = rad*1000
location_radius = None
if st.button('Search'):
    result_ser =location_df[location_df[landmarks] <= rad][landmarks].sort_values().to_dict()
    apartment = []
    distance = []
    for key, value in result_ser.items():
        #apartment.append(key + str(key)+"  ---->  "+str(round((value/1000),2))+' Kms')
        apartment.append(key)
        distance.append(str(round((value/1000),2))+' Kms')
    st.session_state['apartment_options'] = apartment
    st.session_state['apartment_distance']  = distance
else:
    pass
# location_value = None
# if 'apartment_options' in st.session_state:
try:
    location_value = st.radio("Nearby Properties", st.session_state['apartment_options'],captions= st.session_state['apartment_distance'],index=None)
    recommended_properties = recommend_properties_with_scores(location_value, 5)
    st.header('Top similar properties')
    st.dataframe(recommended_properties)
except:
    location_value = None

if location_value:
    st.write(f'{location_value} is selected')

# Test the recommender function using a property name



