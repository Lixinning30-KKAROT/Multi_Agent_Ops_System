from crewai import Task
from textwrap import dedent

def create_ops_tasks(agents, target_industry, campaign_goal):
    trend_watcher, content_creator, compliance_reviewer, chief_editor = agents

    research_task = Task(
        description=dedent(f"目标行业：{target_industry}。\n请使用搜索工具检索该领域最近3天的热点事件或讨论趋势。提取3个最有潜力的切入点。"),
        expected_output="包含3个热点话题及其简要背景的列表。",
        agent=trend_watcher
    )

    writing_task = Task(
        description=dedent(f"基于上一步提取的3个热点，为营销目标“{campaign_goal}”挑选1个最适合的切入点。\n撰写一篇小红书风格的种草文案（包含标题、正文、标签）。"),
        expected_output="一篇完整的新媒体图文草稿，字数300-500字，带有结构化排版和 Emoji。",
        agent=content_creator
    )

    review_task = Task(
        description="调用品牌合规工具，检查上一环节提交的文案。如发现极限词、敏感词或不符合品牌调性的表述，必须强制修改并指出修改原因。",
        expected_output="审核意见报告，以及经过修订的安全版文案全文。",
        agent=compliance_reviewer
    )

    dispatch_task = Task(
        description="接收最终的安全版文案，为其制定一份多渠道（微信、小红书、微博）的分发排期计划，并建议配置哪些数据追踪标签（UTM参数）。",
        expected_output="一份包含最终文案、发布时间表、渠道适配建议和数据埋点策略的综合执行方案 (Markdown 格式)。",
        agent=chief_editor
    )

    return [research_task, writing_task, review_task, dispatch_task]
