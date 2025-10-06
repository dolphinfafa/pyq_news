# 微信朋友圈自动化记录工具

这是一个基于Windows版本微信的自动化工具，可以自动打开微信朋友圈，记录朋友圈内容并保存到本地。

## 功能特点

✨ **自动化操作**
- 自动定位并激活微信窗口
- 自动打开朋友圈
- 自动滚动并提取朋友圈内容

📊 **数据管理**
- 支持JSON和CSV格式保存
- 自动去重功能
- 数据统计和分析
- 支持按作者、关键词搜索
- 可导出为Excel格式

📝 **日志记录**
- 详细的操作日志
- 自动日志轮转和清理

## 系统要求

- **操作系统**: Windows 10/11
- **Python版本**: 3.10.0
- **微信**: Windows版本微信客户端
- **前提条件**: 已在PC上登录微信

## 安装步骤

### 1. 克隆或下载项目

```bash
cd pyq_news
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 验证安装

```bash
python -c "import uiautomation; print('安装成功！')"
```

## 使用方法

### 快速开始

1. **确保微信已登录**
   - 在PC上打开并登录Windows版本微信
   - 保持微信窗口不要最小化

2. **运行采集脚本**

```bash
python wechat_moments_scraper.py
```

3. **查看采集结果**
   - 数据保存在 `moments_data` 目录
   - JSON格式: `moments_YYYYMMDD_HHMMSS.json`
   - CSV格式: `moments_YYYYMMDD_HHMMSS.csv`
   - 日志文件: `moments_data/scraper.log`

### 高级用法

#### 自定义采集参数

编辑 `config.py` 文件：

```python
# 修改滚动次数（影响采集数据量）
SCROLL_COUNT = 30  # 默认20次

# 修改滚动延迟（网络慢时可增加）
SCROLL_DELAY = 2.0  # 默认1.5秒
```

#### 使用数据管理器

```bash
python data_manager.py
```

功能包括：
- 查看数据统计
- 查看作者排行
- 导出所有数据到Excel

#### Python代码调用

```python
from wechat_moments_scraper import WeChatMomentsScraper
from data_manager import MomentsDataManager

# 创建采集器
scraper = WeChatMomentsScraper(save_dir="my_data")

# 运行采集（滚动30次）
scraper.run(scroll_count=30)

# 数据管理
manager = MomentsDataManager(data_dir="my_data")

# 获取统计信息
stats = manager.get_statistics()
print(f"共采集 {stats['total_moments']} 条朋友圈")

# 搜索功能
results = manager.search_by_author("张三")
results = manager.search_by_keyword("旅游")

# 导出到Excel
manager.export_to_excel()

# 清理重复数据
manager.clean_duplicates()
```

## 数据格式说明

### JSON格式

```json
[
  {
    "timestamp": "2025-10-06T12:00:00.000000",
    "author": "用户名",
    "content": "朋友圈内容文字",
    "images": [],
    "time": "1小时前",
    "likes": [],
    "comments": []
  }
]
```

### 字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| timestamp | string | 采集时间戳 |
| author | string | 发布者名称 |
| content | string | 朋友圈文字内容 |
| images | array | 图片列表（待实现） |
| time | string | 发布时间 |
| likes | array | 点赞列表（待实现） |
| comments | array | 评论列表（待实现） |

## 目录结构

```
pyq_news/
├── wechat_moments_scraper.py  # 主采集脚本
├── data_manager.py            # 数据管理模块
├── config.py                  # 配置文件
├── requirements.txt           # 依赖包列表
├── README.md                  # 说明文档
├── run_scraper.bat           # Windows快捷启动脚本
└── moments_data/             # 数据保存目录（自动创建）
    ├── moments_*.json        # 采集的数据
    ├── moments_*.csv         # CSV格式数据
    └── scraper.log          # 运行日志
```

## 常见问题

### Q1: 无法找到微信窗口

**解决方案**:
- 确保微信已启动并登录
- 不要最小化微信窗口
- 检查微信版本是否为最新的Windows客户端

### Q2: 无法打开朋友圈

**解决方案**:
- 程序会自动尝试多种方式打开朋友圈
- 如果自动打开失败，程序会等待10秒
- 在这10秒内手动点击打开朋友圈即可
- 程序会继续执行后续的采集操作

### Q3: 采集的数据不完整

**解决方案**:
- 增加 `SCROLL_COUNT` 参数（在config.py中）
- 增加 `SCROLL_DELAY` 参数，给页面更多加载时间
- 确保网络连接稳定

### Q4: 程序运行很慢

**解决方案**:
- 减少 `SCROLL_DELAY` 参数
- 减少 `SCROLL_COUNT` 参数
- 关闭其他占用资源的程序

### Q5: 出现重复数据

**解决方案**:
```bash
python data_manager.py
# 在代码中取消注释 clean_duplicates() 调用
```

## 注意事项

⚠️ **重要提示**:

1. **使用规范**
   - 本工具仅供个人学习和数据备份使用
   - 请遵守微信用户协议和相关法律法规
   - 不要用于商业用途或侵犯他人隐私

2. **频率控制**
   - 建议不要频繁运行，避免对微信服务器造成压力
   - 建议每天运行不超过3次

3. **数据安全**
   - 采集的数据包含个人信息，请妥善保管
   - 不要将数据上传到公共平台
   - 定期清理不需要的历史数据

4. **技术限制**
   - 本工具基于UI自动化，微信界面更新可能影响功能
   - 不同版本的微信可能需要调整代码
   - 图片、视频等多媒体内容的提取功能待完善

## 更新日志

### v1.0.0 (2025-10-06)
- ✅ 实现基本的朋友圈自动化打开功能
- ✅ 实现朋友圈内容文字提取
- ✅ 实现数据保存（JSON、CSV格式）
- ✅ 实现数据管理和搜索功能
- ✅ 实现自动去重功能
- ✅ 添加详细日志记录

### 待实现功能
- ⏳ 图片下载和保存
- ⏳ 视频信息提取
- ⏳ 点赞和评论信息提取
- ⏳ 更智能的去重算法
- ⏳ GUI界面

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 技术支持

如有问题，请查看日志文件 `moments_data/scraper.log` 获取详细错误信息。

---

**Happy Scraping! 🎉**

