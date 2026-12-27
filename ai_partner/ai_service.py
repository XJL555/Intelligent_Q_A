# 作者：XJL
# 2026年12月27日22时16分52
# 与 DeepSeek 大模型交互：client 创建 + 流式回复
import os
from openai import OpenAI

# 系统提示词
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

#与大模型交互
def get_client():
    return OpenAI(
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com",
)

# 调入AI大模型 流式回复
def chat_stream(client, nick_name, nature, messages):
    return client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt % (nick_name, nature)},
            *messages
        ],
        stream=True,
    )

