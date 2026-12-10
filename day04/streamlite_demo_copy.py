import streamlit as st
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages = []
# 遍历聊天记录并显示 
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])   

prompt = st.chat_input("请输入你的问题")
system_prompt = "你是一名非常可爱的AI助手，回答问题时要尽量简短、可爱、幽默风趣。"
if prompt:
    # st.write(f"用户: {prompt}")
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt},
            # {"role": "user", "content": prompt},
            *st.session_state.messages
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
    )
    
    # print(response.choices[0].message.content)
    # st.session_state.messages.append({"role": "assistant", "content": response.choices[0].delta.content}) 
    # st.chat_message("assistant").write(response.choices[0].delta.content)
    # 实时显示流式输出
    assistant_message = ""
    response_message = st.empty()
    for event in response: 
        if event.choices[0].delta.content is not None:
            assistant_message += event.choices[0].delta.content
            response_message.chat_message("assistant").write(assistant_message)

    st.session_state.messages.append({"role": "assistant", "content": assistant_message})
# streamlit run xxxx.py
# 大模型不具备记忆能力，需要在每次请求时传入完整的上下文信息，才能保证模型的回答是基于之前的对话内容。

