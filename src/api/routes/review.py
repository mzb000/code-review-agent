from pathlib import Path
from typing import List, Optional

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel

router = APIRouter()


class ReviewRequest(BaseModel):
    code: str
    language: str = "python"
    filename: Optional[str] = None


class ReviewResponse(BaseModel):
    status: str
    issues_count: int
    score: float
    summary: dict


@router.post("/review")
async def review_code(request: ReviewRequest):
    from ...agent.core import CodeReviewAgent, AgentConfig

    agent = CodeReviewAgent()
    context = agent.context
    context.code = request.code
    context.language = request.language

    results = {}
    for analyzer in agent.analyzers:
        if analyzer.supports_language(request.language):
            result = await analyzer.analyze(context)
            serialized = dict(result)
            serialized["issues"] = [i.__dict__ for i in result.get("issues", [])]
            results[analyzer.name] = serialized

    try:
        ai_review = await agent.llm_client.review(context)
        results["ai_review"] = ai_review
    except Exception:
        pass

    scored = [r for r in results.values() if isinstance(r, dict) and "score" in r]
    avg_score = sum(r["score"] for r in scored) / max(len(scored), 1)

    return ReviewResponse(
        status="success",
        issues_count=len(context.issues),
        score=round(avg_score, 1),
        summary={"results": results, "issues": [i.__dict__ for i in context.issues]},
    )


@router.post("/review/file")
async def review_uploaded_file(file: UploadFile = File(...)):
    content = await file.read()
    code = content.decode("utf-8")
    ext = Path(file.filename).suffix if file.filename else ".txt"

    lang_map = {".py": "python", ".js": "javascript", ".ts": "typescript", ".java": "java", ".go": "go"}
    language = lang_map.get(ext, "unknown")

    from ...agent.core import CodeReviewAgent
    agent = CodeReviewAgent()
    context = agent.context
    context.code = code
    context.language = language

    for analyzer in agent.analyzers:
        if analyzer.supports_language(language):
            await analyzer.analyze(context)

    return {"status": "success", "issues_count": len(context.issues), "issues": [i.__dict__ for i in context.issues]}
