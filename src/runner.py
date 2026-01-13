import json
import os
from pathlib import Path
from browser_use import Agent
from typing import Optional, Dict, Any


def parse_result(final_result: Any) -> Dict[str, Any]:
    """
    解析 Agent 返回的结果

    Args:
        final_result: Agent 返回的最终结果

    Returns:
        解析后的字典数据
    """
    if isinstance(final_result, str):
        return json.loads(final_result)
    elif isinstance(final_result, dict):
        return final_result
    else:
        # Pydantic model
        return final_result.model_dump()


def save_result(data: Dict[str, Any], filename: str) -> int:
    """
    保存结果到 JSON 文件

    Args:
        data: 要保存的数据字典
        filename: 输出文件名（如果为相对路径，将保存到 data/ 文件夹）

    Returns:
        保存的数据行数
    """
    # 如果文件名不是绝对路径，保存到 data 文件夹
    if not os.path.isabs(filename):
        # 获取项目根目录（假设 runner.py 在 src/ 目录下）
        project_root = Path(__file__).parent.parent
        data_dir = project_root / "data"
        # 确保 data 文件夹存在
        data_dir.mkdir(exist_ok=True)
        # 构建完整路径
        filepath = data_dir / filename
    else:
        filepath = Path(filename)
        # 确保父目录存在
        filepath.parent.mkdir(parents=True, exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    rows_count = len(data.get("rows", []))
    return rows_count


async def run_agent(
    agent: Agent,
    output_file: str,
    success_message: str = "Data extraction successful!",
) -> Optional[Dict[str, Any]]:
    """
    运行 Agent 并处理结果

    Args:
        agent: 配置好的 Agent 实例
        output_file: 输出文件名
        success_message: 成功时的提示消息

    Returns:
        解析后的数据字典，如果失败则返回 None
    """
    history = await agent.run()

    # 获取最终结果
    final_result = history.final_result()

    if final_result:
        print(f"\n{success_message}")

        # 解析结果
        data_to_save = parse_result(final_result)

        # 保存结果
        rows_count = save_result(data_to_save, output_file)
        # 显示保存路径（如果是相对路径，显示完整路径）
        if not os.path.isabs(output_file):
            project_root = Path(__file__).parent.parent
            display_path = project_root / "data" / output_file
        else:
            display_path = output_file
        print(f"Saved {rows_count} rows to {display_path}")

        return data_to_save
    else:
        print("\nAgent finished without a structured result.")
        print("Full history log might contain more info.")
        return None
