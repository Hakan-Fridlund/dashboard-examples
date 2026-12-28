import os
import streamlit as st
import pandas as pd


st.title('Test App Title')
st.header('Test App Header')
st.subheader('Subheader')
st.markdown('This is a **markdown** text')
st.caption('small text')
st.divider()
st.write('hello')

pressed = st.button('Press')
print('First', pressed)

pressed2 = st.button('Press me')
print('second', pressed2)

st.image(os.path.join(os.getcwd(), 'static', 'farglista_svart_bakgrund.png'))

# forms
form_values = {
    'name': None,
    'height': None,
    'gender': None,
    'dob': None
}


st.title('User Information Form')

with st.form(key='user_info_form'):
    form_values['name'] = st.text_input('Enter your name: ')
    form_values['height'] = st.number_input('Enter your height (cm): ')
    form_values['gender'] = st.selectbox('Gender', ['Male', 'Female'])
    form_values['dob'] = st.date_input('Enter your birthdate')

    submit_button = st.form_submit_button(label='Submit')
    if submit_button:
        if not all(form_values.values()):
            st.warning('Please fill in all fields')
        else:
            st.balloons()
            st.write('### Info')
            for (key, value) in form_values.items():
                st.write(f'{key}: {value}')