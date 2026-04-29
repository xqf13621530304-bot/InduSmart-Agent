# InduSmart-Agent MVP

这是一个为工业外贸设计的 AI 协作系统。

## 快速运行
1. 安装依赖: `pip install -r requirements.txt`
2. 运行应用: `streamlit run app.py`

## 核心逻辑
- **Engineering Agent**: 负责解析非标参数（材质、机型、物理限制）。
- **Sales Agent**: 基于工程报告，结合外贸逻辑给出报价区间与交期。
