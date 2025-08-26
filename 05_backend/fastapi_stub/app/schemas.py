from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    # Ảnh mã hoá base64 (stub: chưa dùng thật)
    image_b64: str = Field(..., description="Base64-encoded image data")


class Detection(BaseModel):
    x1: int
    y1: int
    x2: int
    y2: int
    label: str
    score: float


class PredictResponse(BaseModel):
    detections: list[Detection]
    latency_ms: int
