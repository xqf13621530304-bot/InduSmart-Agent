
import streamlit as st
from core_engine import MultiAgentSystem

st.set_page_config(page_title="InduSmart 工业 Agent 专家系统", layout="wide")

st.title("🏭 InduSmart: 工业非标机械技术销售专家系统")
st.markdown("---")

with st.sidebar:
    st.header("配置中心")
    api_key = st.text_input("输入 Gemini API Key", type="password")
    st.info("本系统模拟工程部与销售部的多 Agent 协作流")

inquiry = st.text_area("输入客户询盘内容:", placeholder="例如：我们需要一台自动化的真空乳化机，用于生产化妆品霜剂，产能500L，要求全316不锈钢...")

if st.button("生成技术方案与报价"):
    if not api_key:
        st.warning("请先输入 API Key")
    else:
        with st.spinner("Agent 正在协同办公中..."):
            try:
                system = MultiAgentSystem(api_key)
                
                # 第一步：工程 Agent
                tech_res = system.engineering_agent(inquiry)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("🛠️ 工程专家评估")
                    st.success(f"**可行性:** {tech_res.feasibility}")
                    st.write(f"**配置建议:** {tech_res.spec_recommendation}")
                    st.error(f"**风险提醒:** {', '.join(tech_res.risks)}")
                
                # 第二步：销售 Agent
                sales_res = system.sales_agent(tech_res)
                
                with col2:
                    st.subheader("💰 商务报价建议")
                    st.info(f"**报价区间:** {sales_res.price_range}")
                    st.info(f"**预估交期:** {sales_res.delivery}")
                    st.write(f"**销售建议:** {sales_res.strategy}")
                    
            except Exception as e:
                st.error(f"运行出错: {str(e)}")

st.markdown("---")
st.caption("Developed for Industrial Foreign Trade Efficiency")
