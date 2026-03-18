from storage.db import members
from models.member import Member

def create_member(data):
    member = Member(**data)
    members.append(member)
    return member


def get_member(member_id):
    for m in members:
        if m.id == member_id:
            return m
    return None