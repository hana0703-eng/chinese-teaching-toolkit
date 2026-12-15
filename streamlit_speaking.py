
import streamlit as st

st.set_page_config(
    page_title="華語口說情境對話工具",
    page_icon="💬",
    layout="wide"
)

st.title("💬 華語口說情境對話工具")
st.caption("協助華語教師設計生活化情境對話與口說練習。")

st.divider()

st.subheader("一、設定口說活動")

level = st.selectbox(
    "選擇學生程度",
    ["初級（A1-A2）", "中級（B1-B2）", "高級（C1-C2）"]
)

scenario = st.selectbox(
    "選擇對話情境",
    [
        "餐廳點餐",
        "購物買東西",
        "問路與交通",
        "自我介紹",
        "看醫生",
        "學校生活",
        "租屋與住宿",
        "旅遊與觀光",
        "求職面試",
        "自訂情境"
    ]
)

custom_scenario = ""
if scenario == "自訂情境":
    custom_scenario = st.text_input(
        "請輸入自訂情境",
        placeholder="例如：在圖書館借書"
    )

role_a = st.text_input("角色 A", value="顧客")
role_b = st.text_input("角色 B", value="店員")

goal = st.text_input(
    "本次口說學習目標",
    value="能夠使用禮貌用語提出需求"
)

phrases = st.text_area(
    "希望學生練習的詞語或句型",
    placeholder="例如：請問、多少錢、我想要、可以嗎？"
)

dialogue_length = st.select_slider(
    "對話長度",
    options=["短篇（4輪）", "中篇（8輪）", "長篇（12輪）"]
)

st.divider()

st.subheader("二、產生情境對話")

def make_dialogue(level, scenario, role_a, role_b, goal, phrases):
    topic = custom_scenario if scenario == "自訂情境" else scenario

    if level == "初級（A1-A2）":
        language_note = "使用簡單、常見的生活詞語及短句。"
    elif level == "中級（B1-B2）":
        language_note = "使用較完整的句型、原因說明及簡單複句。"
    else:
        language_note = "使用自然且多樣的表達方式，加入較複雜的語意與互動。"

    rounds = {
        "短篇（4輪）": 4,
        "中篇（8輪）": 8,
        "長篇（12輪）": 12
    }[dialogue_length]

    lines = []
    for i in range(rounds):
        speaker = role_a if i % 2 == 0 else role_b
        lines.append(f"{speaker}：____________________________")

    phrase_text = phrases.strip() if phrases.strip() else "教師自行補充"

    return f"""
# 華語口說情境對話學習單

**情境：** {topic}

**學生程度：** {level}

**角色 A：** {role_a}

**角色 B：** {role_b}

**學習目標：** {goal}

## 一、重要詞語與句型

{phrase_text}

## 二、對話練習

{chr(10).join(lines)}

## 三、口說任務

1. 請學生兩人一組，分別扮演角色 A 與角色 B。
2. 根據情境完成對話。
3. 嘗試使用本課學習的詞語及句型。

## 四、教師教學提醒

- {language_note}
- 鼓勵學生使用完整句子表達。
- 引導學生依照實際情境調整說話方式。
"""

if st.button("產生口說學習單", type="primary"):
    if scenario == "自訂情境" and not custom_scenario.strip():
        st.warning("請先輸入自訂情境。")
    elif not role_a.strip() or not role_b.strip():
        st.warning("請填寫兩個角色名稱。")
    else:
        result = make_dialogue(
            level, scenario, role_a, role_b, goal, phrases
        )

        st.session_state["dialogue_result"] = result

if "dialogue_result" in st.session_state:
    st.divider()
    st.subheader("三、口說學習單預覽")

    st.markdown(st.session_state["dialogue_result"])

    st.download_button(
        label="下載口說學習單",
        data=st.session_state["dialogue_result"],
        file_name="speaking_worksheet.md",
        mime="text/markdown"
    )

    st.text_area(
        "完整學習單文字（可複製及修改）",
        value=st.session_state["dialogue_result"],
        height=300
    )

st.divider()
st.caption("華語教師備課系統｜口說情境對話輔助")
