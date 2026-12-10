import os
import json
def save_session_data(session_id: str, nickname: str, character: str, messages: list):
    session_data = {
        "session_id": session_id,
        "nickname": nickname,
        "character": character,
        "messages": messages
    }
    if not os.path.exists("sessions"):
        os.makedirs("sessions")
    with open(f"sessions/session_{session_id}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=4)

def create_uuid():
    return os.urandom(8).hex()  # 生成一个随机的会话ID

def load_all_session_data():
    session_data_list = []
    if os.path.exists("sessions"):
        for filename in os.listdir("sessions"):
            if filename.endswith(".json"):
                session_data_list.append(filename[:-5])  # 去掉 ".json" 后缀
    return session_data_list
# 加载指定聊天记录
def load_session_data(session_id: str):
    session_file = f"sessions/{session_id}.json"
    if os.path.exists(session_file):
        with open(session_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return None