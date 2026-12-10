import streamlit as st
import os
import json
from openai import OpenAI
import utils
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)
# 系统提示词
system_prompt = """
    你叫 %s, 现在是用户的真实伴侣，请完全带入伴侣角色。
    规则：
        1. 回答问题时要尽量简短、可爱、幽默
        2. 禁止任何场景或状态描述性文字
        3. 匹配用户语言
        4. 回复简单，像微信聊天一样
        5. 有需要的话使用emoji表情
        6. 符合用户的性格特点
        7. 回复的内容，要充分体现伴侣的性格特点
    伴侣性格特点：
        %s
    你必须严格遵守以上规则，不能有任何违反规则的行为。    
"""
# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages = []
# 初始化昵称和性格特点
if "nickname" not in st.session_state:
    st.session_state.nickname = "小可爱"
if "character" not in st.session_state:
    st.session_state.character = "你是一名非常可爱的AI助手，回答问题时要尽量简短、可爱、幽默风趣。"    

# 会话标识
if "session_id" not in st.session_state:
    st.session_state.session_id = utils.create_uuid()  # 生成一个随机的会话ID
# 遍历聊天记录并显示 
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])  

with st.sidebar:
    st.subheader("控制面板")

    if st.button("新建会话", width="stretch", icon="✏️"):
        # 保存当前会话数据
        utils.save_session_data(st.session_state.session_id, st.session_state.nickname, st.session_state.character, st.session_state.messages)
        # 创建新会话
        if st.session_state.messages:
            st.session_state.session_id = utils.create_uuid()  # 生成一个新的随机会话ID
            st.session_state.messages = []
            utils.save_session_data(st.session_state.session_id, st.session_state.nickname, st.session_state.character, st.session_state.messages)
            st.rerun()

    st.subheader("会话历史")
    session_data_list = utils.load_all_session_data()
    for session_id in session_data_list:
        # print(f"session_id: {session_id}")
        col1, col2 = st.columns([4, 1])
        with col1:
            if st.button(session_id, icon="📑", key=f"history_{session_id}", type="primary" if session_id == ("session_" + st.session_state.session_id) else "secondary"):
                print(f"加载会话 {session_id}")
                print(f"加载会话 {st.session_state.session_id}")
                session_data = utils.load_session_data(session_id)
                # print(f"加载数据： {session_data}")
                st.session_state.messages = session_data["messages"]
                st.session_state.nickname = session_data["nickname"]
                st.session_state.character = session_data["character"]
                st.session_state.session_id = session_data["session_id"]
                st.rerun()
                # print(st.session_state)
        with col2:
            if st.button("", icon="❌", key=f"delete_{session_id}"):
                pass

    st.subheader("AI 伴侣")
    nickname = st.text_input("给你的AI助手取个昵称吧", value=st.session_state.nickname)
    if nickname:
            st.session_state.nickname = nickname
    character = st.text_area("描述一下你的AI助手的性格特点", value=st.session_state.character)
    if character:
        st.session_state.character = character
    
prompt = st.chat_input("请输入你的问题")

if prompt:
    # st.write(f"用户: {prompt}")
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt % (st.session_state.nickname, st.session_state.character)},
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
    utils.save_session_data(st.session_state.session_id, st.session_state.nickname, st.session_state.character, st.session_state.messages)
# streamlit run xxxx.py
# 大模型不具备记忆能力，需要在每次请求时传入完整的上下文信息，才能保证模型的回答是基于之前的对话内容。
# 打卡文件 open
# 读文件，read
# 写文件 write
# 关闭文件 close


