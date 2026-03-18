from fastapi import APIRouter, HTTPException
from services.member_service import create_member, get_member

router = APIRouter()

@router.post("/members/")
def add_member(member: dict):
    return create_member(member)


@router.get("/members/{member_id}")
def get_member_details(member_id: int):
    member = get_member(member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member