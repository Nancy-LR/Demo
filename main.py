import streamlit as st
import pandas as pd
from utils import dataframe_agent


# 图表绘制函数
def draw_chart(chart_data, chart_type):
    try:
        df = pd.DataFrame(chart_data["data"], columns=chart_data["columns"])
        df = df.set_index(df.columns[0])
        if chart_type == "bar":
            st.bar_chart(df)
        elif chart_type == "line":
            st.line_chart(df)
        elif chart_type == "scatter":
            st.scatter_chart(df)
    except:
        st.error("图表生成失败")

st.title("💡CSV 智能数据分析工具")
st.markdown("### 支持：上传 | 预览 | 问答 | 自动图表")

# 侧边栏API输入
with st.sidebar:
    st.subheader("🔑 设置")
    api_key = st.text_input("DeepSeek API Key", type="password")

upload_file = st.file_uploader("上传 CSV 文件", type="csv")
if upload_file:
    df = pd.read_csv(upload_file)
    st.session_state["df"] = df

    with st.expander("查看原始数据"):
        st.dataframe(df)

user_query = st.text_area("输入你的问题（可生成图表）")

if st.button("开始分析"):
    if not api_key:
        st.warning("请输入API Key")
    elif "df" not in st.session_state:
        st.warning("请上传CSV文件")
    else:
        with st.spinner("AI 分析中..."):
            res = dataframe_agent(api_key, st.session_state.df, user_query)

            if "answer" in res:
                st.success(res["answer"])
            if "table" in res:
                st.table(pd.DataFrame(res["table"]["data"], columns=res["table"]["columns"]))
            if "bar" in res:
                draw_chart(res["bar"], "bar")
            if "line" in res:
                draw_chart(res["line"], "line")
            if "scatter" in res:
                draw_chart(res["scatter"], "scatter")