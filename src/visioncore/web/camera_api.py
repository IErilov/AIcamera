from fastapi.responses import StreamingResponse
from fastapi import APIRouter
from detection.detection_AIcam import AICamera

router = APIRouter(tags="CamAPI")

@router.get("/video")
def video():
    return StreamingResponse(
        AICamera(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )