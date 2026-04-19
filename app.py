import streamlit as st
from api_calling import find_error,hints,solution
from PIL import Image
from google import genai



st.title("code debugger:")
st.header("drop your mistake code's screenshot and i will fix it for you.!")
st.divider()

with st.sidebar:
    st.header("Controls")
    image = st.file_uploader("Uploade your screenshot: ",
                             type=['jpg','jpeg','png'],
                            #  accept_multiple_files=False
                             )
    
    option = st.selectbox("Select one option :",
                          ('hints','solution'))
    btn = st.button("click button",type='primary')
if btn:
    if not image:
        st.error("Please upload an image...")
    if not option:
        st.error("you must need to select an option")
    if image and option:
        pil_image =Image.open(image)
        with st.container(border=True):
            st.header("Mistakes:")
            with st.spinner("Ai is finding your mistake..."):
                errors = find_error(pil_image)
                st.markdown(errors)
        if option == 'hints':
            with st.container(border=True):
                st.header("Hints:")
                with st.spinner("Ai is finding your hints..."):
                    hints = hints(pil_image)
                    st.markdown(hints)

                    
        if option =='solution':
            with st.container(border=True):
                st.header("Solution:")
                with st.spinner("Ai is finding your solution..."):
                    solution = solution(pil_image)
                    st.markdown(solution)


