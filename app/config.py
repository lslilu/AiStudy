"""配置读取工具：从项目根目录的 .env 文件加载配置。

不依赖任何第三方库；读取优先级为：环境变量 > .env 文件 > 默认值。
"""

import os
from pathlib import Path

# 项目根目录（本文件位于 app/ 下，向上一级）
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"


def _load_env(path=ENV_PATH):
    """解析 .env 文件，返回 {key: value} 字典。"""
    data = {}
    if not path.exists():
        return data
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key:
                data[key] = value
    return data


def get(key, default=None):
    """读取配置项：优先环境变量，其次 .env 文件，最后默认值。"""
    return os.environ.get(key) or _load_env().get(key) or default


def deepseek_config():
    """返回 DeepSeek 接口所需的配置项。"""
    return {
        "api_key": get("DEEPSEEK_API_KEY"),
        "base_url": get("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
        "model": get("DEEPSEEK_MODEL", "deepseek-chat"),
    }
