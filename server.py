import tempfile
from pathlib import Path

import vtracer
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Image to SVG API is running", "docs": "/docs"}

# For this prototype. CORS is not authentication or access protection.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

MAX_UPLOAD_BYTES = 5 * 1024 * 1024
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}


@app.post("/convert")
async def convert_image(file: UploadFile = File(...)):
    suffix = Path(file.filename or "").suffix.lower()

    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Please upload a PNG, JPG, JPEG, or WebP image.",
        )

    image_data = await file.read(MAX_UPLOAD_BYTES + 1)

    if len(image_data) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail="Image must be smaller than 5 MB.",
        )

    if not image_data:
        raise HTTPException(status_code=400, detail="The uploaded file is empty.")

    with tempfile.TemporaryDirectory() as temp_dir:
        input_path = Path(temp_dir) / f"input{suffix}"
        output_path = Path(temp_dir) / "output.svg"
        input_path.write_bytes(image_data)

        try:
            vtracer.convert_file(str(input_path), str(output_path))
            svg_data = output_path.read_bytes()
        except Exception as error:
            raise HTTPException(
                status_code=400,
                detail=f"Could not convert this image: {error}",
            ) from error

    return Response(content=svg_data, media_type="image/svg+xml")