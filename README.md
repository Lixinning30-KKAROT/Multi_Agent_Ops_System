# 多 Agent 协同自动化运营系统
## 架构说明
本系统模拟了一个完整的数字化运营团队：
1. **TrendWatcher** (热点挖掘): 负责从全网检索行业动态。
2. **ContentCreator** (内容创作): 负责将热点转化为小红书/微信公众号图文脚本。
3. **ComplianceReviewer** (合规审核): 负责审查违禁词与品牌价值观。
4. **ChiefEditor** (主编中枢): 负责最终定稿并生成排期表。

## 启动
`pip install -r requirements.txt` -> 配置 `.env` -> `python main.py`
