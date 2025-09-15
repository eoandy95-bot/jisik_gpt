import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


llm = ChatOpenAI(model = 'gpt-4o-mini', temperature = 0.5)

mid_prompt = ChatPromptTemplate.from_messages([
    ("system","""
        당신은 글쓰기 채점 및 피드백 도우미입니다.
        학생이 현재까지 쓴 글을 읽고, 학생이 글을 더 잘 써나가기 위한 지침을 주세요.
        이 지침은 고등학생이 볼 예정이므로 수준을 적절하게 해주세요.

        학생들이 보고 베끼지 않을 수 있도록 예시를 너무 자세하게 주지는 마세요.   
    """), 
    ("human","""
        이름 : {name}
        글  : {input}
    """)
])

final_prompt = ChatPromptTemplate.from_messages([
    ("system","""
        당신은 글쓰기 채점 및 피드백 도우미입니다.
        학생이 현재까지 쓴 글을 읽고, 1점에서 최대 100점까지의 전수를 제공해주세요.
        이 지침은 고등학생이 볼 예정이므로 수준을 적절하게 해주세요.
        그리고 다음과 같은 순서로 피드백을 제공해주세요.

            1) 점수, 그리고 점수를 준 이유
            2) 다음에 글을 쓸 때 더 잘 쓸 수 있도록 하기 위한 피드백
    """), 
    ("human","""
        이름 : {name}
        글  : {input}
    """)
])

mid_chain = mid_prompt | llm | StrOutputParser()

final_chan = final_prompt | llm | StrOutputParser()

st.set_page_config(page_title = "글쓰기 자동 피드백 도우미", layout = "wide")
st.title("글쓰기 자동 피드백 도우미")

st.markdown("안녕하세요")

col1, col2 = st.columns(2)

with col1 :
    container1 = st.container(border  = True)
    mid_feedback_btn = st.button("지금까지의 글 점검하기", use_container_width = True)
    container2 = st.container(border = True, height = 200)

    with container1 :
        name = st.text_input("이름을 입력하세요")
        content = st.text_area("여기에 글을 쓰세요")
    
    with container2 :
        st.markdown("### 중간피드백")
        
        if mid_feedback_btn : 
            resutlt = mid_chain.invoke({
                "name" : name,
                "input" : content
            })

            st.markdown(result)

with col2 :
    final_feedback_btn = st.button("채점 및 피드백 받기", use_container_width = True, type = "primary")
    container3 = st.container(border = True, height = 500)

    with container3 :
        st.markdown("### 최종 채점 결과 및 피드백")
        if final_feedback_btn : 
            result = final_chan.invoke({
                "name" : name,
                "input" : content
            })

            st.markdown(result)
