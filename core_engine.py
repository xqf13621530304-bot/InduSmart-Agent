
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List

class TechReport(BaseModel):
    feasibility: str = Field(description="技术可行性评估")
    spec_recommendation: str = Field(description="核心参数建议(如材质、转速)")
    risks: List[str] = Field(description="潜在风险点")

class SalesQuote(BaseModel):
    price_range: str = Field(description="预估美金报价区间")
    delivery: str = Field(description="预估交期")
    strategy: str = Field(description="销售话术建议")

class MultiAgentSystem:
    def __init__(self, api_key: str):
        self.llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=api_key)

    def engineering_agent(self, inquiry: str):
        parser = PydanticOutputParser(pydantic_object=TechReport)
        prompt = ChatPromptTemplate.from_template(
            "你是一名资深的机械工程专家。请针对以下客户需求进行非标定制化分析：\n需求：{inquiry}\n{format_instructions}"
        )
        chain = prompt | self.llm | parser
        return chain.invoke({"inquiry": inquiry, "format_instructions": parser.get_format_instructions()})

    def sales_agent(self, tech_report: TechReport):
        parser = PydanticOutputParser(pydantic_object=SalesQuote)
        prompt = ChatPromptTemplate.from_template(
            "你是一名工业机械外贸经理。根据技术评估报告给出报价建议：\n报告：{report}\n{format_instructions}"
        )
        chain = prompt | self.llm | parser
        return chain.invoke({"report": tech_report.json(), "format_instructions": parser.get_format_instructions()})
