from browser_use import Agent
from pydantic import BaseModel
from typing import Optional, Type
from browser_use.llm.openai.chat import ChatOpenAI
from browser_use.browser.session import BrowserSession

from .config import get_llm, get_browser_session


def create_agent(
    task: str,
    output_model_schema: Type[BaseModel],
    llm: Optional[ChatOpenAI] = None,
    browser_session: Optional[BrowserSession] = None,
    generate_gif: bool = True,
) -> Agent:
    """
    创建并配置 Agent 实例

    Args:
        task: 任务描述字符串
        output_model_schema: 输出数据模型（Pydantic BaseModel）
        llm: LLM 实例，如果为 None 则从配置获取
        browser_session: BrowserSession 实例，如果为 None 则从配置获取
        generate_gif: 是否生成 GIF 调试文件

    Returns:
        配置好的 Agent 实例
    """
    if llm is None:
        llm = get_llm()

    if browser_session is None:
        browser_session = get_browser_session()

    agent = Agent(
        task=task,
        llm=llm,  # If llm is None, it uses browser-use cloud via BROWSER_USE_API_KEY
        browser_session=browser_session,
        output_model_schema=output_model_schema,
        generate_gif=generate_gif,
    )

    return agent
