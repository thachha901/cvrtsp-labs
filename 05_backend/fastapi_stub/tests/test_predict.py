from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_predict_stub_ok():
    payload = {"image_b64": "dGVzdA=="}  # "test"
    r = client.post("/predict", json=payload)
    j = r.json()
    assert r.status_code == 200
    assert "detections" in j and isinstance(j["detections"], list)
    assert "latency_ms" in j and isinstance(j["latency_ms"], int)
    assert len(j["detections"]) == 1
    det = j["detections"][0]
    for k in ("x1", "y1", "x2", "y2", "label", "score"):
        assert k in det


def test_predict_validation_error():
    # Thiếu image_b64 → phải 422
    r = client.post("/predict", json={})
    assert r.status_code == 422
