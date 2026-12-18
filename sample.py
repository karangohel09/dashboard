import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title='Admin DashBoard',
    page_icon='*&*',
    layout='wide'
)

st.title('Admin DashBoard Creation')
st.caption('Welcome To My DashBoard')

st.sidebar.title('Projects Dashboard')

menus = st.sidebar.radio(
    'Navigation',
    ['DashBoard', 'Users', 'Settings', 'Analytics']
)

if menus == 'DashBoard':
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        'Total Users',  # Heading
        "1,050",  # Data
        "+5%"  # Increment & Decrement
    )

    col2.metric(
        'Total Revenue',
        '$25,000',
        '+10%'
    )

    col3.metric(
        'Total Orders',
        '250+',
        '+9%'
    )

    col4.metric(
        'Total Amount',
        '$96,000',
        '-10%'
    )

    st.subheader('Monthly Chart')

    data = pd.DataFrame({
        'Month': ['Jan', 'Feb', 'Mar', 'April', 'May'],
        'Temp': ['20 C', '30 C', '40 C', '15 C', '77 F']
    })

    fig = px.bar(
        data,
        x='Month',
        y='Temp',
        color='Temp',
        template='plotly_white'
    )

    st.plotly_chart(fig, use_container_width=True)
