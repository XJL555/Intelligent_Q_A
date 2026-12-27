# 作者：XJL
# 2026年12月25日23时07分07
# 页面配置，侧边状态栏，聊天主区域
import streamlit as st
from datetime import datetime
from session_manager import (generate_session_name, save_session,load_session_list, load_session, delete_session,
)
from ai_service import get_client, chat_stream

#页面
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="💡",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)
#大标题
st.title("AI智能伴侣")
#logo
st.logo("☁️")

#初始化聊天信息
if 'messages' not in st.session_state:
    st.session_state.messages = []

#助手名称
if "nack_name" not in st.session_state:
    st.session_state.nack_name = "小美"

#助手性格
if "nature" not in st.session_state:
    st.session_state.nature = "温柔可爱"

#会话标识
if "current_session" not in st.session_state:
    st.session_state.current_session = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#展示聊天消息
st.text(f"会话名称：{st.session_state.current_session}")
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    else:
        st.chat_message("assistant").write(message["content"])

#左边侧边栏
with st.sidebar:
    st.subheader("系统设置")
    #新会话按钮
    if st.button("新建会话",width="stretch",icon="📝"):
        #1.保存当前会话
        save_session()
        # 2.创建新会话
        if st.session_state.messages:#如果当前会话有消息,
            st.session_state.messages = []
            st.session_state.current_session = generate_session_name()
            save_session()
            st.rerun()#重新运行页面

    #会话列表展示
    st.subheader("会话列表")
    session_list = load_session_list()
    for session in session_list:
        col1, col2 = st.columns([4,1])#将一行分成2份，4:1的比例
        with col1:
            #加载历史会话
            if st.button(session,width="stretch",icon="📄",type="primary" if session == st.session_state.current_session else "secondary"):#涉及三元运算符，根据会话是否为当前会话，判断按钮类型
                load_session(session)
                st.rerun()#重新运行页面
        with col2:
            #删除会话按钮
            if st.button("",width="stretch",icon="❌",key=f"delete_{session}",type="primary" if session == st.session_state.current_session else "secondary"):
                delete_session(session)
                st.rerun()#重新运行页面

#生成分隔线
    st.divider()

    #名称输入框
    nick_name = st.text_input("名称",placeholder="请输入助手名称",value=st.session_state.nack_name)
    if nick_name:
        st.session_state.nack_name = nick_name
    #性格输入框
    nature = st.text_input("性格",placeholder="请输入助手性格",value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

#与大模型交互
client = get_client()

#消息输入框
prompt = st.chat_input("请输入您想问的问题")
if prompt:
    st.chat_message("user").write(prompt)
    print(prompt)
    #保存用户输入的提示词
    st.session_state.messages.append({"role": "user","content": prompt})
    response = chat_stream(client,nick_name,nature,st.session_state.messages)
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

    #保存当前会话
    save_session()
