"""
配置文件
"""

# 数据保存配置
SAVE_DIR = "moments_data"  # 数据保存目录
SAVE_FORMATS = ["json", "csv"]  # 保存格式

# 采集配置
SCROLL_COUNT = 20  # 默认滚动次数（次数越多，采集数据越多）
SCROLL_DELAY = 1.5  # 每次滚动后的延迟时间（秒）
FIND_WINDOW_TIMEOUT = 10  # 查找窗口超时时间（秒）

# 微信窗口配置
WECHAT_CLASS_NAME = "WeChatMainWndForPC"  # 微信主窗口类名
MOMENTS_WINDOW_NAME = "朋友圈"  # 朋友圈窗口名称

# 日志配置
LOG_LEVEL = "INFO"  # 日志级别
LOG_ROTATION = "1 day"  # 日志轮转周期
LOG_RETENTION = "7 days"  # 日志保留时间

# 去重配置
ENABLE_DEDUPLICATION = True  # 是否启用去重

