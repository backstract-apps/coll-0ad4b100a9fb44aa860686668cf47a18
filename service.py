from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_join2(db: Session):

    p = aliased(models.Progress)
    query = db.query(models.Users, p)

    query = query.join(
        p,
        and_(
            models.Users.username == p.module_name,
            models.Users.username == p.module_name,
            models.Users.email == p.module_name,
        ),
    )

    cvbmnbbnm = query.first()

    if cvbmnbbnm:
        s1, s2 = cvbmnbbnm
        cvbmnbbnm = {
            "cvbmnbbnm_1": s1.to_dict() if hasattr(s1, "to_dict") else vars(s1),
            "cvbmnbbnm_2": s2.to_dict() if hasattr(s2, "to_dict") else vars(s2),
        }

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"dfgbh": cvbmnbbnm},
    }
    return res


async def get_join1(db: Session):

    o = aliased(models.Roles)
    query = db.query(models.Users, o)

    query = query.join(
        o, and_(models.Users.username == o.role_name, models.Users.email == o.role_name)
    )

    join1 = query.first()

    if join1:
        s1, s2 = join1
        join1 = {
            "join1_1": s1.to_dict() if hasattr(s1, "to_dict") else vars(s1),
            "join1_2": s2.to_dict() if hasattr(s2, "to_dict") else vars(s2),
        }

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"join1": join1},
    }
    return res
