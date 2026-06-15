from fastapi import APIRouter, Depends, File, HTTPException, Request, UploadFile, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.limiter import limiter
from app.models import User
from app.schemas.user import UserResponse
from app.services.cloudinary import upload_avatar

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
@limiter.limit("5/minute")
def get_current_user_profile(
    request: Request,
    current_user: User = Depends(get_current_user),
):
    return current_user


@router.patch("/me/avatar", response_model=UserResponse)
async def update_avatar(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="File must be an image")

    file_bytes = await file.read()
    avatar_url = upload_avatar(file_bytes, public_id=str(current_user.id))
    current_user.avatar_url = avatar_url
    db.commit()
    db.refresh(current_user)
    return current_user
