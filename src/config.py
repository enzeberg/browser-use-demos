"""配置管理 - 环境变量、LLM 和 BrowserSession 配置"""

import os
from dotenv import load_dotenv
from browser_use.browser.session import BrowserSession
from browser_use.llm.openai.chat import ChatOpenAI
from typing import Optional
from playwright.sync_api import sync_playwright

load_dotenv()


# 获取 Playwright Chromium 的默认路径（如果已安装）
def _get_playwright_chromium_path() -> Optional[str]:
    """获取 Playwright Chromium 的可执行文件路径"""
    # 方法1: 尝试通过 Playwright API 获取
    try:
        playwright = sync_playwright().start()
        path = playwright.chromium.executable_path
        playwright.stop()
        # 验证路径是否存在
        if path and os.path.exists(path):
            return path
    except Exception:
        pass

    # 方法2: 尝试直接检查常见的 Playwright 安装位置
    # macOS 默认位置
    home = os.path.expanduser("~")
    common_paths = [
        os.path.join(
            home,
            "Library/Caches/ms-playwright/chromium-*/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        ),
        os.path.join(
            home,
            "Library/Caches/ms-playwright/chromium-*/chrome-mac-x64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
        ),
    ]

    import glob

    for pattern in common_paths:
        matches = glob.glob(pattern)
        if matches:
            path = matches[0]  # 使用第一个匹配的路径
            if os.path.exists(path):
                return path

    return None


# 默认浏览器路径（延迟获取，避免在模块加载时启动 playwright）
_DEFAULT_BROWSER_PATH: Optional[str] = None


def _get_default_browser_path() -> Optional[str]:
    """获取默认浏览器路径（延迟初始化）"""
    global _DEFAULT_BROWSER_PATH
    if _DEFAULT_BROWSER_PATH is None:
        _DEFAULT_BROWSER_PATH = _get_playwright_chromium_path()
    return _DEFAULT_BROWSER_PATH


def validate_api_keys() -> bool:
    """验证是否至少有一个 API Key 可用"""
    browser_use_key = os.getenv("BROWSER_USE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if not browser_use_key and not openai_key:
        print("Error: No API key found in environment.")
        print("Please set BROWSER_USE_API_KEY or OPENAI_API_KEY in your .env file.")
        return False
    return True


def get_llm() -> Optional[ChatOpenAI]:
    """
    根据环境变量初始化 LLM
    - 如果设置了 BROWSER_USE_API_KEY，返回 None（使用 Browser-Use Cloud）
    - 如果设置了 OPENAI_API_KEY，返回 ChatOpenAI 实例
    """
    browser_use_key = os.getenv("BROWSER_USE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if browser_use_key:
        print("Using Browser-Use API Key (Cloud Models)...")
        return None
    elif openai_key:
        print("Using OpenAI API Key...")
        return ChatOpenAI(model="gpt-4o", api_key=openai_key)
    else:
        return None


def get_browser_session(executable_path: Optional[str] = None) -> BrowserSession:
    """
    创建并返回 BrowserSession 实例

    Args:
        executable_path: 浏览器可执行文件路径，如果为 None 则使用 Playwright Chromium（如果已安装）

    Returns:
        BrowserSession 实例
    """
    # 如果指定了路径，使用指定的路径
    if executable_path is not None:
        return BrowserSession(executable_path=executable_path)

    # 否则尝试使用 Playwright Chromium 路径
    playwright_path = _get_default_browser_path()
    if playwright_path is not None:
        # 验证路径是否存在
        if os.path.exists(playwright_path):
            print(f"Using Playwright Chromium: {playwright_path}")
            return BrowserSession(executable_path=playwright_path)
        else:
            print(
                f"Warning: Playwright Chromium path found but file does not exist: {playwright_path}"
            )
            print("Please run: uv run playwright install chromium")

    # 如果 Playwright Chromium 未安装，让 browser-use 尝试自动处理
    # 但建议用户先运行 `playwright install chromium`
    print(
        "Warning: Playwright Chromium not found. Browser-use will attempt to install it automatically."
    )
    print("If this fails, please run: uv run playwright install chromium")
    return BrowserSession()
