import time

from fastapi import APIRouter

from app.schemas import Detection, PredictRequest, PredictResponse

router = APIRouter(tags=["predict"])


@router.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    t0 = time.time()
    # Stub: trả về 1 detection giả lập
    fake_det = Detection(x1=10, y1=10, x2=100, y2=80, label="person", score=0.99)
    return PredictResponse(
        detections=[fake_det],
        latency_ms=int((time.time() - t0) * 1000),
    )
