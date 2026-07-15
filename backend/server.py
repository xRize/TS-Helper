import sys
import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

# Adăugăm rădăcina proiectului în path pentru a importa ts_helper
sys.path.append(str(Path(__file__).parent.parent))

from ts_helper.parser.matlab_parser import parse_text
from ts_helper.output.plot_gen import generate_all_plots_data
from main import _build_systems, _analyze_system
from backend.models import AnalysisResponse, SystemSummaryDTO, AnalysisResultDTO, StepDTO

app = FastAPI(title="TS-Helper API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    code: str

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze(request: AnalyzeRequest):
    try:
        # 1. Parsare
        parsed = parse_text(request.code)
        
        # 2. Construire sisteme
        processing_warnings: list[str] = []
        systems = _build_systems(parsed.statements, processing_warnings)
        warnings = parsed.warnings + processing_warnings
        
        if not systems:
            return AnalysisResponse(
                systems=[],
                success=False,
                warnings=warnings + ["Nu s-au găsit definiții de sisteme valide."],
                error="Intrarea nu conține o definiție de sistem procesabilă.",
            )

        # 3. Analize
        results = []
        for system in systems:
            info = _analyze_system(system)
            
            # Convertim resultatele analizei în DTO-uri
            analyses_dto = []
            for res in info['analyses']:
                steps_dto = [
                    StepDTO(
                        description=s.description,
                        formulas=s.formulas,
                        interpretation=s.interpretation
                    ) for s in res.steps
                ]
                analyses_dto.append(AnalysisResultDTO(
                    title=res.title,
                    theory_intro=res.theory_intro,
                    steps=steps_dto,
                    conclusion=res.conclusion,
                    plots=res.plots
                ))
            
            # Generăm datele pentru ploturi
            plots_data = generate_all_plots_data(system)

            results.append(SystemSummaryDTO(
                name=info['name'],
                tf_latex=info['tf_latex'],
                analyses=analyses_dto,
                plots_data=plots_data
            ))

        return AnalysisResponse(
            systems=results,
            success=True,
            warnings=warnings
        )

    except Exception as e:
        return AnalysisResponse(
            systems=[],
            success=False,
            error=str(e)
        )

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
