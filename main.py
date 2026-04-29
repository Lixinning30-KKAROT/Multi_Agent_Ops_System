import os
from dotenv import load_dotenv
from crewai import Crew, Process
from agents import create_ops_agents
from tasks import create_ops_tasks

load_dotenv()

if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "your-api-key-here":
        print("警告：请在 .env 文件中配置 OPENAI_API_KEY")
        exit(1)

    print("🚀 启动多 Agent 协同运营流水线...\n")

    # 定义本次运营活动的核心参数
    TARGET_INDUSTRY = "人工智能消费级硬件（如AI眼镜、AI耳机）"
    CAMPAIGN_GOAL = "推广即将在下周发布的新款 AI 降噪耳机，吸引年轻职场用户预约盲盒。"

    agents = create_ops_agents()
    tasks = create_ops_tasks(agents, TARGET_INDUSTRY, CAMPAIGN_GOAL)

    ops_crew = Crew(
        agents=list(agents),
        tasks=tasks,
        process=Process.sequential # 严格的串行审批流
    )

    result = ops_crew.kickoff()

    print("\n==========================================")
    print("✅ 最终运营执行方案定稿：")
    print("==========================================")
    print(result)
