from typing import TypedDict, List
from langchain_core.messages import BaseMessage


class AgentState(TypedDict):
    messages: List[BaseMessage]

    # 意图分类
    intent: str | None

    # 解决方案
    solution: str | None

    # 工单
    ticket: dict | None

    # SQL关系查询
    sql: str | None

    # 生成解决方案
    guide: str | None

    # 历史知识库搜索
    retrieve: List[dict] | None

    # 知识库语义判断
    judge: bool | None

    # 知识库内容合成
    synthesize: str | None