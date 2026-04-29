from langchain.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun

# 使用免费的 DDG 搜索模拟全网热点监测工具
search_tool = DuckDuckGoSearchRun()

@tool("Search Internet for Trends")
def search_internet(query: str) -> str:
    \"\"\"用于在互联网上搜索最新的行业新闻、热点话题和竞品动态。\"\"\"
    try:
        return search_tool.invoke(query)
    except Exception as e:
        return f"搜索失败，请检查网络或更换 API: {str(e)}"

@tool("Query Brand Guidelines")
def query_brand_guidelines(topic: str) -> str:
    \"\"\"查询企业内部的品牌合规手册与违禁词库。\"\"\"
    return "合规规则：1. 严禁使用'绝对'、'第一'等极限词。 2. 避免涉及政治与敏感社会争议。 3. 必须包含品牌口号'让科技更有温度'。"
