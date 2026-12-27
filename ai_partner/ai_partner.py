# 作者：XJL
# 2026年12月25日23时07分07
import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
import json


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

#加载所以会话列表信息
def load_session_list():
    session_list = []
    if os.path.exists("session"):
        file_list = os.listdir("session")
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename.replace(".json",""))
    return session_list
#初始化聊天信息
if 'messages' not in st.session_state:
    st.session_state.messages = []


#助手名称
if "nack_name" not in st.session_state:
    st.session_state.nack_name = "小美"

#助手性格
if "nature" not in st.session_state:
    st.session_state.nature = "温柔可爱"

#展示聊天消息
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    else:
        st.chat_message("assistant").write(message["content"])

#系统提示词
system_prompt = """
        你叫 %s，你是一个用户的真实伴侣，完全角色扮演。
        
        规则：
        1.每条回复只发 1 条消息。
        2.禁止任何场景或状态描述性文字。
        3.匹配用户语言。   
        4.简回复，像微信聊天一样。
        5.可以使用表情符号如 ❤️🌸。
        6.以符合伴侣人格的方式说话。
        7.充分体现伴侣的性格特征。

        助手性格：
            %s
        你必须严格遵守上述规则来回应用户。
        """

#会话标识
if "current_session" not in st.session_state:
    st.session_state.current_session = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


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

    #会话列表
    st.subheader("会话列表")
    session_list = load_session_list()
    for session in session_list:
        col1, col2 = st.columns([4,1])#将一行分成2份，4:1的比例
        with col1:
            #加载会话名称
            if st.button(session,width="stretch",icon="📄"):
                pass
        with col2:
            #删除会话按钮
            if st.button("",width="stretch",icon="❌",key=f"delete_{session}"):
                pass

    #名称输入框
    nick_name = st.text_input("名称",placeholder="请输入助手名称",value=st.session_state.nack_name)
    if nick_name:
        st.session_state.nack_name = nick_name
    #性格输入框
    nature = st.text_input("性格",placeholder="请输入助手性格",value=st.session_state.nature)
    if nature:
        st.session_state.nature = nature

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
            {"role": "system", "content": system_prompt % (st.session_state.nack_name,st.session_state.nature)},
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