from crewai import Agent
from tools import search_internet, query_brand_guidelines

def create_ops_agents():
    trend_watcher = Agent(
        role='资深行业热点研究员',
        goal='监控并提炼指定行业的最新趋势与爆款话题',
        backstory='你拥有敏锐的互联网嗅觉，擅长从海量信息中抓取具有病毒传播潜力的关键信息。',
        tools=[search_internet],
        allow_delegation=False,
        verbose=True
    )

    content_creator = Agent(
        role='金牌新媒体文案策划',
        goal='根据热点话题撰写高互动率的社交媒体文案（如小红书笔记、微信推文框架）',
        backstory='你深谙各种社交平台的流量密码，精通使用 Emoji、反转结构和引导评论（CTA）技巧。',
        allow_delegation=False,
        verbose=True
    )

    compliance_reviewer = Agent(
        role='首席风控与法务审核专员',
        goal='严格审查文案中的广告法违禁词、敏感信息及品牌价值观偏离情况',
        backstory='你是以严谨著称的法务专家，宁可牺牲部分创意，也绝对不允许任何可能引发公关危机的文字流出。',
        tools=[query_brand_guidelines],
        allow_delegation=False,
        verbose=True
    )

    chief_editor = Agent(
        role='全渠道运营总监',
        goal='整合审核后的文案，生成最终的多渠道分发排期表与埋点策略',
        backstory='你是整个运营团队的大脑，关注最终的 ROI（投资回报率）与执行落地效率。',
        allow_delegation=False,
        verbose=True
    )

    return trend_watcher, content_creator, compliance_reviewer, chief_editor
