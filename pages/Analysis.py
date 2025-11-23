import streamlit as st
import pickle
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from sklearn.preprocessing import  OrdinalEncoder
import ast
import os
import plotly.figure_factory as ff
st.set_option('deprecation.showPyplotGlobalUse', False)
st.set_page_config(page_title='Plotting Demo')
st.title('Analytics')


# 1. Geo map of all the sectors

st.header('Sector wise price distribution geomap')

new_df = pd.read_csv('Datasets\data_viz1.csv')

# print(new_df)


flat_type = new_df[new_df['property_type']=='flat']
house_type = new_df[new_df['property_type']=='house']

# st.header('Type of Property')
property_type = st.selectbox("Type of Property",['flat','house'])

if property_type =='flat':
    group_df_flat = flat_type.groupby('sector')[['price','price_per_sqft','built_up_area','latitude','longitude']].mean()
    fig = px.scatter_mapbox(group_df_flat, lat='latitude', lon='longitude', size='built_up_area', color='price_per_sqft',
                            zoom=10, size_max=35, mapbox_style='carto-darkmatter', width=1200, height=700,
                            text=group_df_flat.index)
    st.plotly_chart(fig, use_container_width=True)
else:
    group_df_house = house_type.groupby('sector')[['price', 'price_per_sqft', 'built_up_area', 'latitude', 'longitude']].mean()
    fig = px.scatter_mapbox(group_df_house, lat='latitude', lon='longitude', size='built_up_area', color='price_per_sqft',
                            zoom=10, size_max=35, mapbox_style='open-street-map', width=1200, height=700,
                            text=group_df_house.index)
    st.plotly_chart(fig, use_container_width=True)

# 2. wordcloud
# feature_text = pickle.load(open('Datasets/feature_text.pkl','rb'))
st.header("Word cloud for amenities")
df1 = pd.read_csv('Datasets/gurgoan_properties.csv')
df = pd.read_csv('Datasets/gurgoan_missing_value_imputation.csv')

word_cloud_text = df1.merge(df, left_index=True, right_index=True)[['features','sector']]

word_cloud_sector = st.selectbox('Choose the sector',word_cloud_text['sector'])

temp_df = word_cloud_text[word_cloud_text['sector']==word_cloud_sector]

main = []
for item in temp_df['features'].dropna().apply(ast.literal_eval):
    main.extend(item)

feature_text2 = ' '.join(main)

wordcloud = WordCloud(width = 800, height = 800,background_color='white',stopwords=set(['s']),min_font_size=10).generate(feature_text2)

plt.figure(figsize=(8,8),facecolor=None)
plt.imshow(wordcloud,interpolation = 'bilinear')
plt.axis('off')
plt.tight_layout(pad = 0)
st.pyplot()


# 3. scatter plot Analysis of the price and area
st.header('Scatter Plot Area vs Price')

df = pd.read_csv('Datasets/data_viz1.csv')

#

encoder = OrdinalEncoder()
# df['property_type_encode'] = encoder.fit_transform(df[['property_type']])

select_property_type = st.selectbox('Property_type',['flat','house'])

temp = df[df['property_type']==select_property_type]

fig = px.scatter(temp, x='built_up_area',y='price',color = 'agePossession')
st.plotly_chart(fig,use_container_width=True)


# 4. Pie chart, bhk vs sector
st.header('Pie chart for BHK in each sector')

sector_options = df['sector'].unique().tolist()
sector_options.insert(0,'Overall')

pie_selector = st.selectbox('Select the sector',sector_options)

if pie_selector =='Overall':
    temp2 = df
else:
    temp2 = temp2 = df[df['sector']==pie_selector]

fig = px.pie(temp2, names = 'bedRoom',title = 'Bedroom distribution sector wise',color_discrete_sequence=px.colors.sequential.RdBu,hole = 0.4)
st.plotly_chart(fig, use_container_width=True)


### 5 box plot for price vs bhk
st.header("Price distribution over BHK's ")

fig = px.box(df,x = 'bedRoom',y = 'price',title  = 'BHK price range')
st.plotly_chart(fig, use_container_width=True)

## 6. displot of houses and flat's prices


# Separate price lists for each property type
flats = df[df['property_type'] == 'flat']['price']
houses = df[df['property_type'] == 'house']['price']

# Combine them into one list of arrays
hist_data = [flats, houses]

# Labels for the legend
group_labels = ['Flat', 'House']

# Create the distplot (KDE + histogram)
fig = ff.create_distplot(
    hist_data,
    group_labels,
    show_hist=True,     # hide histogram bars
    show_rug=False,      # hide small ticks
    show_curve=True,     # show KDE curve
    colors=['#636EFA', '#EF553B']  # optional colors
)

fig.update_layout(
    title='Price Distribution by Property Type',
    xaxis_title='Price',
    yaxis_title='Density',
    template='plotly_white'
)
st.plotly_chart(fig, use_container_width=True)
st.text("Most of the flats data is concised within 0-5cr, but for houses its spread uptil 10cr ")
