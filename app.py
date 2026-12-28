import os
import streamlit as st
import pandas as pd
from datetime import datetime



st.title('Test App Title')
st.header('Test App Header')
st.subheader('Subheader')
st.markdown('This is a **markdown** text')
st.caption('small text')
st.divider()
st.write('hello')

pressed = st.button('Press 1')
st.write('First', pressed)

pressed2 = st.button('Press 2')
st.write('Second', pressed2)
st.divider()

#image

st.image(os.path.join(os.getcwd(), 'static', 'farglista_svart_bakgrund.png'))
st.divider()

# forms

form_values = {
    'name': None,
    'height': None,
    'gender': None,
    'dob': None
}
min_date = datetime(1910, 1, 1).date()
max_date = datetime.now().date()

st.title('User Information Form')

with st.form(key='user_info_form'):
    form_values['name'] = st.text_input('Enter your name: ')
    form_values['height'] = st.number_input('Enter your height (cm): ')
    form_values['gender'] = st.selectbox('Gender', ['Male', 'Female'])
    form_values['dob'] = st.date_input('Enter your birthdate',value=max_date, max_value=max_date, min_value=min_date)

    submit_button = st.form_submit_button(label='Submit')
    if submit_button:
        if not all(form_values.values()):
            st.warning('Please fill in all fields')
        else:
            st.balloons()
            st.write('### Info')
            for (key, value) in form_values.items():
                st.write(f'{key}: {value}')
st.divider()

# session state counter

if 'counter' not in st.session_state:
    st.session_state.counter = 0

if st.button(f'Push count {st.session_state.counter}'):
    st.session_state.counter += 1
    st.rerun()

if st.button('Reset'):
    st.session_state.counter = 0
    st.rerun()

st.write(f'Counter value: {st.session_state.counter}')

st.divider()

# callbacks

if 'step' not in st.session_state:
    st.session_state.step = 1

if 'info' not in st.session_state:
    st.session_state.info = {}

def go_to_step2(name):
    st.session_state.info['name'] = name
    st.session_state.step = 2

def go_to_step1():
    st.session_state.step = 1


if st.session_state.step == 1:
    st.header('Part 1: Info')

    name = st.text_input('Name', value=st.session_state.info.get('name', ''))

    st.button('Next', on_click=go_to_step2, args=(name,))


if st.session_state.step == 2:
    st.header('Part 2: Review')
    st.subheader('Please confirm your name:')
    st.write(f'**Name**: {st.session_state.info.get('name', '')}')

    if st.button('Submit'):
        st.success(f'Great! {st.session_state.info.get('name', '')} it is!')
        st.balloons()
        st.session_state.info = {}

    st.button('Back', on_click=go_to_step1)
