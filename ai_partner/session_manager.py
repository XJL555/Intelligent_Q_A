# 作者：XJL
# 2026年12月27日22时22分08
# 会话管理模块
import os
import json
from datetime import datetime
import streamlit as st

#当前会话标识、
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#保存当前会话的函数
def save_session():
    if st.session_state.current_session:
        # 新建会话
        session_data = {
            "nick_name": st.session_state.nack_name,
            "nature": st.session_state.nature,
            "current_session": generate_session_name(),
            "messages": st.session_state.messages,
        }
        # 如果session目录不存在，创建
        if not os.path.exists("session"):
            os.mkdir("session")
        # 2.保存会话数据
        with open(f"session/{st.session_state.current_session}.json", 'w', encoding='utf-8') as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)

#加载所有会话列表信息
def load_session_list():
    session_list = []
    if os.path.exists("session"):
        file_list = os.listdir("session")
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename.replace(".json",""))
    #将最新的会话排在最前面
    session_list.sort(reverse=True)
    return session_list

#加载指定会话信息
def load_session(session_name):
    try:
        if os.path.exists(f"session/{session_name}.json"):
            with open(f"session/{session_name}.json", 'r', encoding='utf-8') as f:
                session_data = json.load(f)
                st.session_state.current_session = session_name
                st.session_state.messages = session_data["messages"]
                st.session_state.nack_name = session_data["nick_name"]
                st.session_state.nature = session_data["nature"]
    except Exception :
        st.error("加载会话失败")

#删除指定会话信息
def delete_session(session_name):
    try:
        if os.path.exists(f"session/{session_name}.json"):
            os.remove(f"session/{session_name}.json")
            #如果删除的会话是当前会话,则展示新会话
            if session_name == st.session_state.current_session:
                st.session_state.messages = []
                st.session_state.current_session = generate_session_name()
    except Exception :
        st.error("删除会话失败")
