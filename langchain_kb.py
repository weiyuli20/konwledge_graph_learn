# 初始化模型
import os

from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_deepseek import ChatDeepSeek

ds_api_key ="sk-095246078b174543b59d5a7cd71db299"
ds_url="https://api.deepseek.com"
model="deepseek-v4-flash"
model  ="deepseek-chat"

llm = ChatDeepSeek(temperature=0, model=model, api_key=ds_api_key)

print(llm.invoke("你好，我是一个测试消息。"))  # 测试模型是否正常工作

llm_transformer = LLMGraphTransformer(
    llm=llm,
    # ignore_tool_usage=True
    )



async def extract_graph_from_text():
    #三元组抽取
    from langchain_core.documents import Document

    text = """
    Marie Curie, born in 1867, was a Polish and naturalised-French physicist and chemist who conducted pioneering research on radioactivity.
    She was the first woman to win a Nobel Prize, the first person to win a Nobel Prize twice, and the only person to win a Nobel Prize in two scientific fields.
    Her husband, Pierre Curie, was a co-winner of her first Nobel Prize, making them the first-ever married couple to win the Nobel Prize and launching the Curie family legacy of five Nobel Prizes.
    She was, in 1906, the first woman to become a professor at the University of Paris.
    """
    documents = [Document(page_content=text)]
    graph_documents = await llm_transformer.aconvert_to_graph_documents(documents)
    print(f"Nodes:{graph_documents[0].nodes}")
    print(f"Relationships:{graph_documents[0].relationships}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(extract_graph_from_text())


Nodes:[
    Node(id='Marie Curie', type='Person', properties={}), 
    Node(id='Pierre Curie', type='Person', properties={}), 
    Node(id='University Of Paris', type='Organization', properties={})
    ]
Relationships:[
    Relationship(source=Node(id='Marie Curie', type='Person', properties={}), target=Node(id='Pierre Curie', type='Person', properties={}), type='MARRIED', properties={}), 
    Relationship(source=Node(id='Marie Curie', type='Person', properties={}), target=Node(id='University Of Paris', type='Organization', properties={}), type='PROFESSOR', properties={})
    ]



# 可以指定实体类型和关系类型进行过滤
llm_transformer_filtered = LLMGraphTransformer(
    llm=llm,
    allowed_nodes=["Person", "Country", "Organization"],
    allowed_relationships=["NATIONALITY", "LOCATED_IN", "WORKED_AT", "SPOUSE"],
)
graph_documents_filtered = await llm_transformer_filtered.aconvert_to_graph_documents(
    documents
)
print(f"Nodes:{graph_documents_filtered[0].nodes}")
print(f"Relationships:{graph_documents_filtered[0].relationships}")



#为了更精确地定义图谱模式，可以考虑对关系使用三元组方法
allowed_relationships = [
    ("Person", "SPOUSE", "Person"),
    ("Person", "NATIONALITY", "Country"),
    ("Person", "WORKED_AT", "Organization"),
]

llm_transformer_tuple = LLMGraphTransformer(
    llm=llm,
    allowed_nodes=["Person", "Country", "Organization"],
    allowed_relationships=allowed_relationships,
)
graph_documents_filtered = await llm_transformer_tuple.aconvert_to_graph_documents(
    documents
)
print(f"Nodes:{graph_documents_filtered[0].nodes}")
print(f"Relationships:{graph_documents_filtered[0].relationships}")


# node_properties` 参数支持提取节点属性，从而能够创建更详细的图谱。当设置为 `True` 时，LLM 会自主识别并提取相关的节点属性。反之，如果 `node_properties` 定义为字符串列表，LLM 将仅从文本中选择性地检索指定的属性。
llm_transformer_props = LLMGraphTransformer(
    llm=llm,
    allowed_nodes=["Person", "Country", "Organization"],
    allowed_relationships=["NATIONALITY", "LOCATED_IN", "WORKED_AT", "SPOUSE"],
    node_properties=["born_year"],
)
graph_documents_props = await llm_transformer_props.aconvert_to_graph_documents(
    documents
)
print(f"Nodes:{graph_documents_props[0].nodes}")
print(f"Relationships:{graph_documents_props[0].relationships}")


'''
标签：AccidentLevel
公共属性：
  level_code：数字级别 1~8
  level_full_name：正式名称，如“特别重大人身事故”
  event_alias：简称事件名，如“一级人身事件”
  death_min：死亡下限（无则null）
  death_max：死亡上限（无则null）
  injure_heavy_min：重伤下限
  injure_heavy_max：重伤上限
  injure_light_min：轻伤下限
  injure_light_max：轻伤上限
  rule_desc：完整判定文字
'''