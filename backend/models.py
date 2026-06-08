from pydantic import BaseModel
from typing import List, Optional, Any

class StepDTO(BaseModel):
    description: str
    formulas: List[str]
    interpretation: Optional[str] = ""

class AnalysisResultDTO(BaseModel):
    title: str
    theory_intro: Optional[str] = ""
    steps: List[StepDTO]
    conclusion: Optional[str] = ""
    plots: List[str]

class SystemSummaryDTO(BaseModel):
    name: str
    tf_latex: str
    analyses: List[AnalysisResultDTO]
    plots_data: dict # tip -> filename/data

class AnalysisResponse(BaseModel):
    systems: List[SystemSummaryDTO]
    success: bool
    error: Optional[str] = None
    warnings: List[str] = []
