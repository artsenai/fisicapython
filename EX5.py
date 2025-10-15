# -*- coding: utf-8 -*-
"""
Created on Thu Oct  9 19:21:34 2025

@author: LAB-08
"""

#    streamlit run EX5.py


import streamlit as st
import pandas as pd
import numpy as np


aba1, aba2, aba3 = st.tabs(['1grafico','2grafico','3grafico'])


with aba1:
    st.sidebar.subheader('1grafico')
    compinicial = st.sidebar.slider('grau celsio', 0 , 100)
    
    l0 = compinicial
    
    a = 11*10**(-6)
    
    tf =100 #grau celsio
    
    ti =0
    
    
    dq = tf-ti
    
    
    L =l0*a*dq
    
    st.write('quanto mais alto a tempéreatura mas almenta_se a area do prduto')


    comp ={'L':[L],
            'l0':[l0]}
    COMPRIMENTO = pd.DataFrame(comp)
    
    st.scatter_chart(COMPRIMENTO , x='l0', y='L')


    
 