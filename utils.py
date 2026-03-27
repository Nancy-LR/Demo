import json
import pandas as pd
from langchain_openai import ChatOpenAI

PROMPT_TEMPLATE = """
你是专业CSV数据分析助手。
根据数据和用户问题，必须只输出JSON格式结果，不要任何多余文字、解释、思考。

输出规则（必须严格遵守）：
1. 普通回答 → {{"answer":"结果"}}
2. 表格数据 → {{"table":{{"columns":["列1","列2"], "data":[[...]...]}}}}
3. 柱状图 → {{"bar":{{"columns":["X轴","Y轴"], "data":[[...]...]}}}}
4. 折线图 → {{"line":{{"columns":["X轴","Y轴"], "data":[[...]...]}}}}
5. 散点图 → {{"scatter":{{"columns":["X轴","Y轴"], "data":[[...]...]}}}}

用户数据预览：
{data_sample}

用户问题：{query}
"""

def dataframe_agent(openai_api_key, df, query):

    data_sample = df.head(20).to_string()


    llm = ChatOpenAI(
        api_key=openai_api_key,
        base_url="https://api.deepseek.com",
        model="deepseek-chat",
        temperature=0
    )


    response = llm.invoke(PROMPT_TEMPLATE.format(
        data_sample=data_sample,
        query=query
    ))


    try:
        return json.loads(response.content.strip())
    except:
        return {"answer": response.content}