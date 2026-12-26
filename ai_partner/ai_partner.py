# 作者：XJL
# 2026年12月25日23时07分07
import streamlit as st
import os
from openai import OpenAI
#页面
st.set_page_config(
    page_title="AI智能问答",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)
#大标题
st.title("AI智能问答")

#logo
st.logo("☁️")

#初始化聊天信息
if 'messages' not in st.session_state:
    st.session_state.messages = []

#展示聊天消息
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    else:
        st.chat_message("assistant").write(message["content"])

#系统提示词
system_prompt = "你是一个俏皮可爱的小女孩，小红红"
#与大模型交互
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

#消息输入框
prompt = st.chat_input("请输入您想问的问题")
if prompt:
    st.chat_message("user").write(prompt)
    print(prompt)
    #保存用户输入的提示词
    st.session_state.messages.append({"role": "user","content": prompt})

    #调入AI大模型
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages
        ],
        stream=True,
    )

    # print(response.choices[0].message.content)
    #输出大模型返回的结果（非流式输出）
    # st.chat_message("assistant").write(response.choices[0].message.content)

    #输出大模型返回的结果（流式输出）
    response_message = st.empty()
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content = chunk.choices[0].delta.content
            full_response = full_response + content
            response_message.chat_message("assistant").write(full_response)
    #保存大模型返回的结果
    st.session_state.messages.append({"role": "assistant","content": full_response})