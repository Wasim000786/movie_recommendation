import streamlit as st
import joblib
import requests

df=joblib.load('df.pkl')
vectors=joblib.load('vectors.pkl')
model=joblib.load('model.pkl')

st.title("Movie Recommendation System")

item=st.selectbox(label='Select a movies',options=df.name)


if st.button("Recommend"):
    st.header("Here are top 5 Recommendations")
    index=df[df.name==item].index[0]
    test_vector=vectors[index]
    scores,indexes=model.kneighbors([test_vector],n_neighbors=6)
    rows=df.iloc[indexes[0][1:]]
    cols=st.columns(5)
    i=0
    for n,mid in zip(rows.name.values,rows.movie_id.values):
        url=f"http://www.omdbapi.com/?i={mid}&apikey=7bb5bc09"
        resp=requests.get(url)
        purl=resp.json()['Poster']
        with cols[i]:
            st.text(n)
            if purl!='N/A' or purl=='' or purl==None:
                st.image(purl)
            else:
                st.image("default_poster.jpg")
        i+=1
        
