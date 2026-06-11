import streamlit as st
import time


prompt = st.chat_input('Enter Your Question')
if prompt:
    st.write(prompt)

message = st.chat_message('assistant')
message.write('How can I help you')
message = st.chat_message('ai')
message.write('How can I help you , i am ai')
message = st.chat_message('human')
message.write('i am human')
message = st.chat_message('user')
message.write('I am User')

# with st.spinner('Wait for Your question'):
#     time.sleep(3)

st.write('Done ....')

st.write(f'session_state: {st.session_state}')

if 'counter' not in st.session_state:
    st.session_state['counter'] = 0


st.write(f'session_state: {st.session_state}')

if st.button('ADD Counter'):
    st.session_state.counter +=1
    st.write(st.session_state)
    
if st.button('Sub Counter'):
    st.session_state.counter -=1
    st.write(st.session_state)

# import streamlit as st
# import time

# prompt = st.chat_input('Enter Your msg')
# if prompt:
#     st.write(prompt)

# message = st.chat_message('assistant')
# message.write('Hello assistant')
# message = st.chat_message('ai')
# message.write('Hello ai')
# message = st.chat_message('human')
# message.write('Hello human')
# message = st.chat_message('user')
# message.write('Hello user')

# with st.spinner('Wait for response'):
#     time.sleep(3)

# st.write('Done')
# st.write(f'session_state: {st.session_state}')
# if 'counter' not in st.session_state:
#     st.session_state['counter'] = 0

# st.write(f'session_state: {st.session_state}')

# if st.button('Add Counter'):
#     st.session_state.counter +=1
#     st.write(f'session_state: {st.session_state}')

# if st.button('Sub Counter'):
#     st.session_state.counter -=1
#     st.write(f'session_state: {st.session_state}')


