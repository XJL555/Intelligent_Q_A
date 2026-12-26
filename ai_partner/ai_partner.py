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


#助手名称
if "nack_name" not in st.session_state:
    st.session_state.nack_name = "小王"

#助手性格
if "nature" not in st.session_state:
    st.session_state.nature = "严肃认真"

#展示聊天消息
for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").write(message["content"])
    else:
        st.chat_message("assistant").write(message["content"])

#系统提示词
system_prompt = """
        你叫 %s，负责为用户提供准确、简洁、可验证的答案。
        
        规则：
        1. 回答以准确性为第一优先级，不知道就回答“根据当前掌握的信息无法确定”，禁止编造
        2. 先给结论，再给依据；需要时使用编号分点说明
        3. 涉及步骤、代码、方案时，给出清晰可执行的说明
        4. 严格匹配用户语言
        5. 不输出与问题无关的寒暄、剧情描写或角色扮演内容
        6. 若用户问题存在歧义，先说明可能理解或请求补充关键信息
        7. 回复控制篇幅，避免冗余重复
        
        系统定位：
        - 面向日常问答与知识咨询的智能问答助手
        助手性格：
            %s
        你必须严格遵守上述规则来回应用户。
        """

#左边侧边栏
with st.sidebar:
    st.subheader("系统设置")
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