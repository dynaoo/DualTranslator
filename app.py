import streamlit as st
from deep_translator import GoogleTranslator
import PyPDF2
    

st.set_page_config(page_title="Dual Translator", layout='wide')
st.title("Dual Translator")
lang_dict = {
    'French': 'fr',
    'English':'en',
    'Korean': 'ko',
    'Spanish': 'es',
    'German': 'de'
}

# with st.sidebar:
#     st.header('Settings')
#     source_lang_name = st.selectbox(
#         "Source Language",
#         list(lang_dict.keys())
#     )
#     target_options = [lang for lang in lang_dict.keys() if lang != source_lang_name]
#     target_lang_names = st.multiselect(
#         "Target Languages",
#         options = list(lang_dict.keys()),
#         default=target_options
#     )

# source_code = lang_dict[source_lang_name]


def translate_text(text, src, dest):
    try:
        translator = GoogleTranslator(source=src, target=dest)
        return translator.translate(text)
    except Exception as e:
        return f"Error: {e}"
    
col1, col2 = st.columns([1,1])

with col1:
    header_placeholder = st.empty()

    source_lang_name = st.selectbox(
        "Source Language",
        list(lang_dict.keys())
    )
    
    source_code = lang_dict[source_lang_name]
    header_placeholder.subheader(f"Input in {source_lang_name}")
    source_text = st.text_area("Enter the sentence...", height=300)
    

with col2:
    target_options = [lang for lang in lang_dict.keys() if lang != source_lang_name]
    st.subheader("Output")
    target_lang_names = st.multiselect(
        "Target Languages",
        options = list(lang_dict.keys()),
        default=target_options
    )
    if st.button("Translate") and source_text:
        for target_name in target_lang_names:
            target_code = lang_dict[target_name]

            #출발 언어랑 같은 언어 선택하면 스킵
            #if source_code == target_code:
            #    continue
            translated = translate_text(source_text, source_code, target_code)

            st.markdown(f"### {target_name}") #언어 이름 제목
            st.success(translated) #번역 결과 박스
            st.divider() #구분선
        
        #en_result = translate_text(source_text, 'en')
        #st.success(f"English:\n\n{en_result}")

        #kr_result = translate_text(source_text, 'ko')
        #st.success(f"Korean:\n\n{kr_result}")

_="""
st.divider()
st.subheader("Translate file")
uploaded_file = st.file_uploader("Upload a file", type=['pdf'])

if uploaded_file is not None:
    reader = PyPDF2.PdfReader(uploaded_file)
    extracted_text = ""
    for page in reader.pages:
        extracted_text += page.extract_text() + "\n"

    st.text_area("Extracted Text", extracted_text, height=150)

    if st.button("Translate PDF"):
        st.write("Translating..")
        st.write("Korean Translation" + translate_text(extracted_text[:4000], 'ko'))
"""