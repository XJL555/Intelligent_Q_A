# 作者：XJL
# 2026年12月25日21时27分55
import streamlit as st

# 页面布局
st.set_page_config(
    page_title="Ex-stream-ly Cool App",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)

#大标题
st.title("streamlit 的入门演示")
st.header("一级标题")
st.subheader("二级标题")

#段落
st.write("这是一款面向都市新锐人群打造的全新智能电动轿跑，融合动感设计与前沿科技，重新定义日常出行的质感。")
st.write("外观上，车身采用流畅的溜背式线条与低风阻造型，风阻系数低至 0.21Cd，配合贯穿式 LED 灯组与隐藏式门把手，兼具运动感与未来感。内饰以简约科技风为主，15.6 英寸悬浮中控屏搭配全液晶仪表，座舱大面积采用环保软质材料，空间宽敞舒适。")
st.write("动力方面，搭载高效电驱系统，最大功率 200kW，峰值扭矩 380N·m，零百加速仅需 6.5 秒；CLTC 综合续航可达 650 公里，支持快充，30 分钟即可从 30% 充至 80%，有效缓解里程焦虑。")

#图片
st.image("./resource/car.jpg")

#音频
# st.audio("./resource/car.wav")

#视频
# st.video("./resource/car.mp4")

#logo
st.logo("./resource/car.jpg")

#表格

student_data = {
    "姓名": ["王林", "李慕婉", "贝罗", "莫厉海", "石萧"],
    "学号": ["20260001", "20260002", "20260003", "20260004", "20260005"],
    "语文": [98, 90, 59, 29, 80],
    "数学": [88, 78, 65, 70, 39],
    "英语": [99, 89, 87, 59, 62],
    "总分": [285, 257, 211, 158, 181]
}
st.table(student_data)

#输入框
name = st.text_input("请输入姓名")
st.write(f"你输入的姓名是：{name}")

password = st.text_input("请输入密码",type="password")
st.write(f"你输入的密码是：{password}")

#单选

genre = st.radio(
    "What's your favorite movie genre",
    [":rainbow[Comedy]", "***Drama***", "Documentary :movie_camera:"],
    index=None,
)

st.write("You selected:", genre)