import pandas as pd

df=pd.read_csv("metadata.csv")
#print(df.shape)
#print(df.isnull().sum())
print(df.shape)
df= df.dropna(subset=['publish_time','title'])
print(df.shape)

import matplotlib.pyplot as plt

print(df.dtypes)#prints datatype of columns
df['year']= pd.to_datetime(df['publish_time'],format='mixed').dt.year#converts to datetime format
df.dropna(subset=['year'], inplace = True)#drops rows where year is NaN
yearcount=df['year'].value_counts().sort_index()#counts the number of occurrences of each year and sorts them in ascending order
print(yearcount)
"""
# Plotting the number of videos per year
plt.figure(figsize=(12,6))
plt.bar(yearcount.index, yearcount.values)
plt.xlabel('Year')
plt.ylabel('Number of Videos')
plt.title('Number of Videos per Year')
plt.xticks(rotation=45)
plt.show()

# Bar chart of top publishing journals
plt.figure(figsize=(10,6))
top_journals = df['journal'].value_counts().head(10)
plt.bar(top_journals.index, top_journals.values)
plt.xlabel('Journal')
plt.ylabel('Number of Publications')
plt.title('Top Publishing Journals')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()"""


from wordcloud import WordCloud
# Generating a word cloud for video titles
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(' '.join(df['title'].dropna()))
plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud for Video Titles')
plt.show()

import streamlit as st
st.title("Video Metadata Analysis")
st.write("This application analyzes video metadata and provides visualizations.")
st.bar_chart(yearcount)
st.bar_chart(df['journal'].value_counts().head(10))
st.image(WordCloud(width=800, height=400, background_color='white').generate(' '.join(df['title'].dropna())).to_array())
