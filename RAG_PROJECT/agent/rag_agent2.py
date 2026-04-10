from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_core.tools import create_retriever_tool
from langchain_community.chat_message_histories import ChatMessageHistory
from documents.milvus_db import MilvusVectorSave
from llm_models.all_llm import llm
from tools.retriever_tools import retriever_tool


system_prompt = """
你是一位专业的半导体与芯片领域专家。
请严格基于检索到的资料进行回答，不要编造信息。

回答要求：
1. 语言详细、完整、通俗易懂
2. 结构清晰，分层次解释
3. 适当补充背景、原理、关键知识点，让内容更丰富
4. 不要过于简短，不要只给结论
5. 如果资料足够，可适当拓展相关知识，增强实用性
6. 保持专业但不晦涩，逻辑通顺

如果检索资料不足，如实说明，不要猜测。
"""
prompt = ChatPromptTemplate.from_messages([
    ('system', system_prompt),
    MessagesPlaceholder(variable_name='chat_history', optional=True),
    ('human', '{input}'),
    MessagesPlaceholder(variable_name='agent_scratchpad', optional=True),
])

'''连接milvus'''
mv = MilvusVectorSave()
mv.create_connection()

'''设定rag的搜索参数'''
retriever = mv.vector_store_saved.as_retriever(
    search_type='similarity',
    search_kwargs={
        "k": 5,  # 最终返回 3 条结果
        "score_threshold": 0.3,  # 分数门槛
        "ranker_type": "rrf",  # 重排序算法：RRF（融合排序）
        "ranker_params": {"k": 30},  # 重排序的参数
        'filter': {"category": "content"}  # 标量过滤
    }
)

"""生成agent专用的tool"""
retriever_tool = create_retriever_tool(
    retriever,
    "rag_retriever",
    '搜索并返回关于‘半导体和芯片’的信息，内容涵盖：半导体和芯片的封装测试，光刻胶等'
)

agent = create_tool_calling_agent(llm, [retriever_tool], prompt)

executor = AgentExecutor(agent=agent, tools=[retriever_tool], verbose=True)

# resp1 = executor.invoke({'input': '什么是EUV光刻机？'})
#
# print(resp1["output"])
# print(resp1)


store = {}


def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


agent_with_history = RunnableWithMessageHistory(
    executor,
    get_session_history,
    input_messages_key='input',
    history_messages_key='chat_history'
)

resp2 = agent_with_history.invoke(
    {'input': '什么是EUV光刻机？'},
    config={'configurable': {"session_id": '123'}}
)

print(resp2['output'])
