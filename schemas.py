from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_id: int
    role_name: str


class ReadRoles(BaseModel):
    role_id: int
    role_name: str
    class Config:
        from_attributes = True


class Users(BaseModel):
    user_id: int
    username: str
    email: str
    password: str
    role_id: Optional[int]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    user_id: int
    username: str
    email: str
    password: str
    role_id: Optional[int]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Progress(BaseModel):
    progress_id: int
    user_id: Optional[int]=None
    module_name: Optional[str]=None
    completion_percent: Optional[int]=None
    last_updated: Optional[datetime.date]=None


class ReadProgress(BaseModel):
    progress_id: int
    user_id: Optional[int]=None
    module_name: Optional[str]=None
    completion_percent: Optional[int]=None
    last_updated: Optional[datetime.date]=None
    class Config:
        from_attributes = True


