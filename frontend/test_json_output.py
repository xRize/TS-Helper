import sympy as sp
from ts_helper.models.system import System
from ts_helper.analysis.time_response import analyze_step_response
import json
from pydantic import TypeAdapter
from backend.models import AnalysisResponse, SystemSummaryDTO, AnalysisResultDTO, StepDTO

H = System.from_tf([2, 1], [1, 5, 8], name='H')
res = analyze_step_response(H)

# Map to DTO
step_dtos = [StepDTO(description=s.description, formulas=s.formulas, interpretation=s.interpretation) for s in res.steps]
analysis_dto = AnalysisResultDTO(
    title=res.title,
    theory_intro=res.theory_intro,
    steps=step_dtos,
    conclusion=res.conclusion,
    plots=res.plots
)

system_dto = SystemSummaryDTO(
    name=H.name,
    tf_latex=sp.latex(H.tf_expr),
    analyses=[analysis_dto],
    plots_data={}
)

response = AnalysisResponse(systems=[system_dto], success=True)
print(response.model_dump_json(indent=2))
