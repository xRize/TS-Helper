from pydantic import BaseModel
from typing import List, Dict, Optional, Any

class StepModel(BaseModel):
    description: str
    formulas: List[str]
    interpretation: str = ""

class AnalysisResultModel(BaseModel):
    title: str
    theory_intro: str = ""
    steps: List[StepModel]
    conclusion: str = ""
    plots: List[str]

class SystemInfoModel(BaseModel):
    name: str
    tf_latex: str
    analyses: List[AnalysisResultModel]
    plots_data: Dict[str, Any]

class AnalysisResponse(BaseModel):
    systems: List[SystemInfoModel]
    warnings: List[str]
