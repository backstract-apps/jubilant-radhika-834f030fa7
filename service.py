from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_achievements(request: Request, db: Session):

    query = db.query(models.Achievements)

    achievements_all = query.all()
    achievements_all = (
        [new_data.to_dict() for new_data in achievements_all]
        if achievements_all
        else achievements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_all": achievements_all},
    }
    return res


async def get_achievements_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Achievements)
    query = query.filter(and_(models.Achievements.id == id))

    achievements_one = query.first()

    achievements_one = (
        (
            achievements_one.to_dict()
            if hasattr(achievements_one, "to_dict")
            else vars(achievements_one)
        )
        if achievements_one
        else achievements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_one": achievements_one},
    }
    return res


async def post_achievements(
    request: Request,
    db: Session,
    raw_data: schemas.PostAchievements,
):
    name: str = raw_data.name
    badge_type: str = raw_data.badge_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "badge_type": badge_type,
        "created_at_dt": created_at_dt,
    }
    new_achievements = models.Achievements(**record_to_be_added)
    db.add(new_achievements)
    db.commit()
    # db.refresh(new_achievements)
    achievements_inserted_record = new_achievements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_inserted_record": achievements_inserted_record},
    }
    return res


async def put_achievements_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAchievementsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    badge_type: str = raw_data.badge_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Achievements)
    query = query.filter(and_(models.Achievements.id == id))
    achievements_edited_record = query.first()

    if achievements_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "badge_type": badge_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(achievements_edited_record, key, value)

        db.commit()

        # db.refresh(achievements_edited_record)

        achievements_edited_record = (
            achievements_edited_record.to_dict()
            if hasattr(achievements_edited_record, "to_dict")
            else vars(achievements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_edited_record": achievements_edited_record},
    }
    return res


async def delete_achievements_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Achievements)
    query = query.filter(and_(models.Achievements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        achievements_deleted = record_to_delete.to_dict()
    else:
        achievements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"achievements_deleted": achievements_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "username": username,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    username: str = raw_data.username
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "username": username,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    tests_completed: Union[int, float] = raw_data.tests_completed
    average_wpm: float = raw_data.average_wpm
    best_wpm: float = raw_data.best_wpm
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "best_wpm": best_wpm,
        "average_wpm": average_wpm,
        "created_at_dt": created_at_dt,
        "tests_completed": tests_completed,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    # db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    tests_completed: Union[int, float] = raw_data.tests_completed
    average_wpm: float = raw_data.average_wpm
    best_wpm: float = raw_data.best_wpm
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "best_wpm": best_wpm,
            "average_wpm": average_wpm,
            "created_at_dt": created_at_dt,
            "tests_completed": tests_completed,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        # db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_user_achievements(request: Request, db: Session):

    query = db.query(models.UserAchievements)

    user_achievements_all = query.all()
    user_achievements_all = (
        [new_data.to_dict() for new_data in user_achievements_all]
        if user_achievements_all
        else user_achievements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_achievements_all": user_achievements_all},
    }
    return res


async def get_user_achievements_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

    query = db.query(models.UserAchievements)
    query = query.filter(and_(models.UserAchievements.user_id == user_id))

    user_achievements_one = query.first()

    user_achievements_one = (
        (
            user_achievements_one.to_dict()
            if hasattr(user_achievements_one, "to_dict")
            else vars(user_achievements_one)
        )
        if user_achievements_one
        else user_achievements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_achievements_one": user_achievements_one},
    }
    return res


async def post_user_achievements(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserAchievements,
):
    user_id: Union[int, float] = raw_data.user_id
    achievement_id: Union[int, float] = raw_data.achievement_id
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "earned_at_dt": earned_at_dt,
        "achievement_id": achievement_id,
    }
    new_user_achievements = models.UserAchievements(**record_to_be_added)
    db.add(new_user_achievements)
    db.commit()
    # db.refresh(new_user_achievements)
    user_achievements_inserted_record = new_user_achievements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "user_achievements_inserted_record": user_achievements_inserted_record
        },
    }
    return res


async def put_user_achievements_user_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserAchievementsUserId,
):
    user_id: Union[int, float] = raw_data.user_id
    achievement_id: Union[int, float] = raw_data.achievement_id
    earned_at_dt: str = convert_to_datetime(raw_data.earned_at_dt)

    query = db.query(models.UserAchievements)
    query = query.filter(and_(models.UserAchievements.user_id == user_id))
    user_achievements_edited_record = query.first()

    if user_achievements_edited_record:
        for key, value in {
            "user_id": user_id,
            "earned_at_dt": earned_at_dt,
            "achievement_id": achievement_id,
        }.items():
            setattr(user_achievements_edited_record, key, value)

        db.commit()

        # db.refresh(user_achievements_edited_record)

        user_achievements_edited_record = (
            user_achievements_edited_record.to_dict()
            if hasattr(user_achievements_edited_record, "to_dict")
            else vars(user_achievements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_achievements_edited_record": user_achievements_edited_record},
    }
    return res


async def delete_user_achievements_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

    query = db.query(models.UserAchievements)
    query = query.filter(and_(models.UserAchievements.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_achievements_deleted = record_to_delete.to_dict()
    else:
        user_achievements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_achievements_deleted": user_achievements_deleted},
    }
    return res


async def get_typing_sessions(request: Request, db: Session):

    query = db.query(models.TypingSessions)

    typing_sessions_all = query.all()
    typing_sessions_all = (
        [new_data.to_dict() for new_data in typing_sessions_all]
        if typing_sessions_all
        else typing_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"typing_sessions_all": typing_sessions_all},
    }
    return res


async def get_typing_sessions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.TypingSessions)
    query = query.filter(and_(models.TypingSessions.id == id))

    typing_sessions_one = query.first()

    typing_sessions_one = (
        (
            typing_sessions_one.to_dict()
            if hasattr(typing_sessions_one, "to_dict")
            else vars(typing_sessions_one)
        )
        if typing_sessions_one
        else typing_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"typing_sessions_one": typing_sessions_one},
    }
    return res


async def post_typing_sessions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTypingSessions,
):
    user_id: Union[int, float] = raw_data.user_id
    wpm: float = raw_data.wpm
    accuracy: float = raw_data.accuracy
    mode: str = raw_data.mode
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "wpm": wpm,
        "mode": mode,
        "user_id": user_id,
        "accuracy": accuracy,
        "created_at_dt": created_at_dt,
    }
    new_typing_sessions = models.TypingSessions(**record_to_be_added)
    db.add(new_typing_sessions)
    db.commit()
    # db.refresh(new_typing_sessions)
    typing_sessions_inserted_record = new_typing_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"typing_sessions_inserted_record": typing_sessions_inserted_record},
    }
    return res


async def put_typing_sessions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTypingSessionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    wpm: float = raw_data.wpm
    accuracy: float = raw_data.accuracy
    mode: str = raw_data.mode
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.TypingSessions)
    query = query.filter(and_(models.TypingSessions.id == id))
    typing_sessions_edited_record = query.first()

    if typing_sessions_edited_record:
        for key, value in {
            "id": id,
            "wpm": wpm,
            "mode": mode,
            "user_id": user_id,
            "accuracy": accuracy,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(typing_sessions_edited_record, key, value)

        db.commit()

        # db.refresh(typing_sessions_edited_record)

        typing_sessions_edited_record = (
            typing_sessions_edited_record.to_dict()
            if hasattr(typing_sessions_edited_record, "to_dict")
            else vars(typing_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"typing_sessions_edited_record": typing_sessions_edited_record},
    }
    return res


async def delete_typing_sessions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.TypingSessions)
    query = query.filter(and_(models.TypingSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        typing_sessions_deleted = record_to_delete.to_dict()
    else:
        typing_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"typing_sessions_deleted": typing_sessions_deleted},
    }
    return res
