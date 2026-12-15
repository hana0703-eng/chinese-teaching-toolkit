
import streamlit as st
import re
from collections import Counter

st.set_page_config(
    page_title="華語閱讀分級與改寫工具",
    page_icon="📖",
    layout="wide"
)

st.title("📖 華語閱讀分級與改寫工具")
st.caption("協助華語教師分析閱讀文本難度，並提供分級改寫參考。")

st.divider()

text = st.text_area(
    "請輸入要分析的中文文章",
    height=250,
    placeholder="請在這裡貼上中文文章..."
)

level = st.selectbox(
    "請選擇目標學習程度",
    ["初級（A1-A2）", "中級（B1-B2）", "高級（C1-C2）"]
)

def analyze_text(content):
    sentences = [
        s.strip() for s in re.split(r"[。！？!?；;]", content)
        if s.strip()
    ]
    chinese_chars = re.findall(r"[\u4e00-\u9fff]", content)
    words = re.findall(r"[\u4e00-\u9fff]{2,}", content)

    return {
        "字數": len(chinese_chars),
        "句子數": len(sentences),
        "平均句長": round(
            len(chinese_chars) / max(len(sentences), 1), 1
        ),
        "較長詞語": [
            word for word, count in Counter(words).most_common(10)
        ]
    }

def give_advice(data, target):
    advice = []

    if target == "初級（A1-A2）":
        advice.extend([
            "使用較短的句子，避免單句包含太多資訊。",
            "優先使用生活中常見的詞語。",
            "減少抽象概念及複雜的連接詞。",
            "適度增加例子，幫助理解文章內容。"
        ])
    elif target == "中級（B1-B2）":
        advice.extend([
            "保留部分複句，協助學生理解句子之間的關係。",
            "解釋較少見的詞語及文化概念。",
            "適度使用因果、轉折及比較句型。",
            "保留文章主要觀點與段落結構。"
        ])
    else:
        advice.extend([
            "保留較完整的論述及抽象概念。",
            "可使用較豐富的詞彙與複雜句型。",
            "注意文章的語氣、邏輯及論證關係。",
            "鼓勵學生分析作者觀點與隱含意義。"
        ])

    if data["平均句長"] > 30:
        advice.append("原文平均句長較長，可考慮適度拆分句子。")

    return advice

if st.button("開始分析文本", type="primary"):
    if not text.strip():
        st.warning("請先輸入文章內容。")
    else:
        result = analyze_text(text)

        st.subheader("一、文本基本分析")

        col1, col2, col3 = st.columns(3)
        col1.metric("中文字數", result["字數"])
        col2.metric("句子數", result["句子數"])
        col3.metric("平均句長", result["平均句長"])

        st.subheader("二、詞語觀察")
        if result["較長詞語"]:
            st.write("文章中出現的詞語片段（供教師檢視）：")
            st.write("、".join(result["較長詞語"]))
        else:
            st.write("目前沒有足夠的詞語資料。")

        st.subheader("三、目標程度")
        st.info(f"目前選擇：{level}")

        st.subheader("四、文本改寫建議")
        for item in give_advice(result, level):
            st.write("• " + item)

        st.subheader("五、原文內容")
        st.write(text)

        st.subheader("六、教師改寫工作區")
        st.caption(
            "以下提供可編輯的改寫區。請依照上方分析結果，"
            "調整詞彙、句長及句型。"
        )

        revised = st.text_area(
            "請在此輸入改寫後的文章",
            value=text,
            height=250,
            key="revised_text"
        )

        st.download_button(
            "下載改寫後文章",
            data=revised,
            file_name="reading_text.txt",
            mime="text/plain"
        )

st.divider()
st.caption("華語教師備課系統｜閱讀文本分析與改寫輔助")
