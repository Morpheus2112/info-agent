import os
from google import genai
from google.genai import types

def summarize_data(github_data, news_data, job_data, conference_data):
    """Uses Gemini to summarize the fetched data into a beautiful markdown report in Chinese."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "⚠️ 未设置 GEMINI_API_KEY 环境变量，无法生成 AI 摘要。请在界面的侧边栏中配置。"
    
    try:
        client = genai.Client(api_key=api_key)
        
        prompt = f"""
请你作为一位专业的科研与技术情报分析师，将以下我收集到的最新信息（包含生物信息学和人工智能/机器学习的开源项目、论文新闻和工作机会）整理成一份结构清晰、排版美观的中文每日简报。

要求：
1. 语言：流利的中文。
2. 风格：专业、简洁、有洞察力。
3. 格式：Markdown。请使用 Emoji 装饰标题，让它看起来非常现代化和美观。
4. 结构：
   - 🌟 核心洞察 (用一小段话总结今天的重点内容)
   - 🧬 生物信息学前沿 (论文与新闻)
   - 🤖 AI与机器学习动态 (论文与新闻)
   - 💻 开源技术雷达 (GitHub项目推荐，附带星星数和描述)
   - 💼 职场雷达 (工作或者机会信息)
   - 📅 学术与行业会议 (提炼近期的重要会议时间与内容)

以下是收集到的原始数据（部分数据可能是英文，请翻译并在摘要中用中文呈现）：

【GitHub 开源项目】
{github_data}

【行业论文与新闻】
{news_data}

【招聘信息】
{job_data}

【行业会议】
{conference_data}
请提取出真正有价值的内容并进行简报撰写，不要原封不动地输出：
"""
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.3
            )
        )
        return response.text
    except Exception as e:
        return f"生成摘要时出错: {e}"
