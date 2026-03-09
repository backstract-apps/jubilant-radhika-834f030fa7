from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    tests_completed: Optional[Union[int, float]]=None
    average_wpm: Optional[float]=None
    best_wpm: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    tests_completed: Optional[Union[int, float]]=None
    average_wpm: Optional[float]=None
    best_wpm: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class TypingSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    wpm: Optional[float]=None
    accuracy: Optional[float]=None
    mode: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTypingSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    wpm: Optional[float]=None
    accuracy: Optional[float]=None
    mode: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Achievements(BaseModel):
    name: Optional[str]=None
    badge_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAchievements(BaseModel):
    name: Optional[str]=None
    badge_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserAchievements(BaseModel):
    user_id: int
    achievement_id: int
    earned_at_dt: Optional[Any]=None


class ReadUserAchievements(BaseModel):
    user_id: int
    achievement_id: int
    earned_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAchievements(BaseModel):
    name: Optional[str]=None
    badge_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAchievementsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    badge_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    username: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    tests_completed: Optional[Union[int, float]]=None
    average_wpm: Optional[Any]=None
    best_wpm: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    tests_completed: Optional[Union[int, float]]=None
    average_wpm: Optional[Any]=None
    best_wpm: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserAchievements(BaseModel):
    user_id: Union[int, float] = Field(...)
    achievement_id: Union[int, float] = Field(...)
    earned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserAchievementsUserId(BaseModel):
    user_id: Union[int, float] = Field(...)
    achievement_id: Union[int, float] = Field(...)
    earned_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTypingSessions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    wpm: Optional[Any]=None
    accuracy: Optional[Any]=None
    mode: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTypingSessionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    wpm: Optional[Any]=None
    accuracy: Optional[Any]=None
    mode: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAchievementsIdQueryParams(BaseModel):
    """Query parameter validation for get_achievements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAchievementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_achievements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserAchievementsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_user_achievements_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUserAchievementsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_achievements_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetTypingSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_typing_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTypingSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_typing_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
