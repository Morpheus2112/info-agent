import streamlit as st
import os
from dotenv import load_dotenv

from data_sources.github_fetcher import fetch_github_repos
from data_sources.news_fetcher import fetch_rss_news
from data_sources.job_fetcher import fetch_jobs
from data_sources.conference_fetcher import fetch_conferences
from agent.summarizer import summarize_data

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Bioinfo & AI Agent 🧬🤖", page_icon="🧬", layout="wide")

st.title("🧬 生物信息学 & AI 智能情报聚合台")
st.markdown("欢迎使用您的定制情报 Agent。在这里您可以一键获取最新的生物信息学前沿进展、AI 动态、开源项目以及相关行业机会。")

with st.sidebar:
    st.header("⚙️ 设置")
    api_key = st.text_input("Gemini API Key", value=os.environ.get("GEMINI_API_KEY", ""), type="password")
    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
    
    st.markdown("---")
    st.info("💡 **提示**: 您的 Agent 会自动抓取 GitHub、Biorxiv、arXiv 等数据源，并用大语言模型进行降噪和提取。")

if st.button("🚀 开始获取今日情报", type="primary"):
    with st.spinner("正在前往各大站点抓取数据 (这可能需要几秒钟)..."):
        github_data = fetch_github_repos()
        news_data = fetch_rss_news()
        job_data = fetch_jobs()
        conference_data = fetch_conferences()
        
    st.success("✅ 情报数据抓取完成！")
    st.markdown("---")
    
    api_key_present = bool(os.environ.get("GEMINI_API_KEY"))
    
    if api_key_present:
        with st.spinner("正在使用大语言模型进行情报提炼与排版 (请稍候)..."):
             summary = summarize_data(github_data, news_data, job_data, conference_data)
        st.markdown(summary)
        
        with st.expander("👀 查看原始抓取数据源"):
            st.json({
                "github": github_data,
                "news": news_data,
                "jobs": job_data,
                "conferences": conference_data
            })
    else:
        st.info("💡 检测到未配置 Gemini API 密钥，已为您降级为**纯净聚合模式**（直接展示获取的最新数据，无 AI 增广分析）。如需 AI 分析提炼，请填入密钥。")
        
        st.subheader("🧬 生物信息学前沿 & AI 新闻")
        for item in news_data:
            st.markdown(f"- **[{item['title']}]({item['url']})**  \n  *{item['source']}*  \n  <small>{item['summary'][:150]}...</small>", unsafe_allow_html=True)
            
        st.subheader("💻 GitHub 最新高星开源项目")
        for item in github_data:
            st.markdown(f"- **[{item['title']}]({item['url']})** ⭐ {item['stars']}  \n  _{item['topic']}_: {item['description']}")
            
        st.subheader("💼 职场雷达 (最新相关岗位)")
        for item in job_data:
            st.markdown(f"- **[{item['title']}]({item['url']})**  \n  *{item['source']}*")
            
        st.subheader("📅 会议预告 (近期学术与行业会议)")
        for item in conference_data:
            st.markdown(f"- **[{item['title']}]({item['url']})**  \n  *{item['source']}*")
else:
    st.info("👈 请点击上方按钮，让 Agent 去为您收集今日最新资讯。")
