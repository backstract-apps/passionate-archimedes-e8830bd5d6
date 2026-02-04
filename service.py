from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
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


async def get_items_sold_item_id(
    request: Request, db: Session, item_id: Union[int, float]
):

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))

    items_sold_one = query.first()

    items_sold_one = (
        (
            items_sold_one.to_dict()
            if hasattr(items_sold_one, "to_dict")
            else vars(items_sold_one)
        )
        if items_sold_one
        else items_sold_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_one": items_sold_one},
    }
    return res


async def get_mayson_platform_auth(request: Request, db: Session):

    query = db.query(models.MaysonPlatformAuth)

    mayson_platform_auth_all = query.all()
    mayson_platform_auth_all = (
        [new_data.to_dict() for new_data in mayson_platform_auth_all]
        if mayson_platform_auth_all
        else mayson_platform_auth_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_all": mayson_platform_auth_all},
    }
    return res


async def get_mayson_platform_auth_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))

    mayson_platform_auth_one = query.first()

    mayson_platform_auth_one = (
        (
            mayson_platform_auth_one.to_dict()
            if hasattr(mayson_platform_auth_one, "to_dict")
            else vars(mayson_platform_auth_one)
        )
        if mayson_platform_auth_one
        else mayson_platform_auth_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_one": mayson_platform_auth_one},
    }
    return res


async def post_mayson_request_logger(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonRequestLogger,
):
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message
    query_params: str = raw_data.query_params

    record_to_be_added = {
        "path": path,
        "style": style,
        "method": method,
        "ts_utc": ts_utc,
        "message": message,
        "client_ip": client_ip,
        "user_agent": user_agent,
        "duration_ms": duration_ms,
        "status_code": status_code,
        "query_params": query_params,
        "content_length": content_length,
    }
    new_mayson_request_logger = models.MaysonRequestLogger(**record_to_be_added)
    db.add(new_mayson_request_logger)
    db.commit()
    db.refresh(new_mayson_request_logger)
    mayson_request_logger_inserted_record = new_mayson_request_logger.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_inserted_record": mayson_request_logger_inserted_record
        },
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


async def get_products(request: Request, db: Session):

    query = db.query(models.Products)

    products_all = query.all()
    products_all = (
        [new_data.to_dict() for new_data in products_all]
        if products_all
        else products_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_all": products_all},
    }
    return res


async def get_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    products_one = query.first()

    products_one = (
        (
            products_one.to_dict()
            if hasattr(products_one, "to_dict")
            else vars(products_one)
        )
        if products_one
        else products_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_one": products_one},
    }
    return res


async def post_products(
    request: Request,
    db: Session,
    raw_data: schemas.PostProducts,
):
    name: str = raw_data.name
    price: str = raw_data.price

    record_to_be_added = {"name": name, "price": price}
    new_products = models.Products(**record_to_be_added)
    db.add(new_products)
    db.commit()
    db.refresh(new_products)
    products_inserted_record = new_products.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_inserted_record": products_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "email": email,
            "password": password,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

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


async def delete_products_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        products_deleted = record_to_delete.to_dict()
    else:
        products_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_deleted": products_deleted},
    }
    return res


async def post_items_sold(
    request: Request,
    db: Session,
    raw_data: schemas.PostItemsSold,
):
    quantity: Union[int, float] = raw_data.quantity
    price_per_item: Union[int, float] = raw_data.price_per_item
    price: float = raw_data.price

    record_to_be_added = {
        "price": price,
        "quantity": quantity,
        "price_per_item": price_per_item,
    }
    new_items_sold = models.ItemsSold(**record_to_be_added)
    db.add(new_items_sold)
    db.commit()
    db.refresh(new_items_sold)
    items_sold_inserted_record = new_items_sold.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_inserted_record": items_sold_inserted_record},
    }
    return res


async def delete_items_sold_item_id(
    request: Request, db: Session, item_id: Union[int, float]
):

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        items_sold_deleted = record_to_delete.to_dict()
    else:
        items_sold_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_deleted": items_sold_deleted},
    }
    return res


async def get_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    mayson_request_logger_one = query.first()

    mayson_request_logger_one = (
        (
            mayson_request_logger_one.to_dict()
            if hasattr(mayson_request_logger_one, "to_dict")
            else vars(mayson_request_logger_one)
        )
        if mayson_request_logger_one
        else mayson_request_logger_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_one": mayson_request_logger_one},
    }
    return res


async def get_items_sold(request: Request, db: Session):

    query = db.query(models.ItemsSold)

    items_sold_all = query.all()
    items_sold_all = (
        [new_data.to_dict() for new_data in items_sold_all]
        if items_sold_all
        else items_sold_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_all": items_sold_all},
    }
    return res


async def put_items_sold_item_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutItemsSoldItemId,
):
    item_id: Union[int, float] = raw_data.item_id
    quantity: Union[int, float] = raw_data.quantity
    price_per_item: Union[int, float] = raw_data.price_per_item
    price: float = raw_data.price

    query = db.query(models.ItemsSold)
    query = query.filter(and_(models.ItemsSold.item_id == item_id))
    items_sold_edited_record = query.first()

    if items_sold_edited_record:
        for key, value in {
            "price": price,
            "item_id": item_id,
            "quantity": quantity,
            "price_per_item": price_per_item,
        }.items():
            setattr(items_sold_edited_record, key, value)

        db.commit()

        db.refresh(items_sold_edited_record)

        items_sold_edited_record = (
            items_sold_edited_record.to_dict()
            if hasattr(items_sold_edited_record, "to_dict")
            else vars(items_sold_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_sold_edited_record": items_sold_edited_record},
    }
    return res


async def delete_mayson_request_logger_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_request_logger_deleted = record_to_delete.to_dict()
    else:
        mayson_request_logger_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_deleted": mayson_request_logger_deleted},
    }
    return res


async def get_mayson_request_logger(request: Request, db: Session):

    query = db.query(models.MaysonRequestLogger)

    mayson_request_logger_all = query.all()
    mayson_request_logger_all = (
        [new_data.to_dict() for new_data in mayson_request_logger_all]
        if mayson_request_logger_all
        else mayson_request_logger_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_request_logger_all": mayson_request_logger_all},
    }
    return res


async def put_mayson_platform_auth_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonPlatformAuthId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))
    mayson_platform_auth_edited_record = query.first()

    if mayson_platform_auth_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at": created_at,
        }.items():
            setattr(mayson_platform_auth_edited_record, key, value)

        db.commit()

        db.refresh(mayson_platform_auth_edited_record)

        mayson_platform_auth_edited_record = (
            mayson_platform_auth_edited_record.to_dict()
            if hasattr(mayson_platform_auth_edited_record, "to_dict")
            else vars(mayson_platform_auth_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_edited_record": mayson_platform_auth_edited_record
        },
    }
    return res


async def delete_mayson_platform_auth_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        mayson_platform_auth_deleted = record_to_delete.to_dict()
    else:
        mayson_platform_auth_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"mayson_platform_auth_deleted": mayson_platform_auth_deleted},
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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"name": name, "email": email, "password": password}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_mayson_platform_auth(
    request: Request,
    db: Session,
    raw_data: schemas.PostMaysonPlatformAuth,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at: datetime.datetime = raw_data.created_at

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at": created_at,
    }
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    db.refresh(new_mayson_platform_auth)
    mayson_platform_auth_inserted_record = new_mayson_platform_auth.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_platform_auth_inserted_record": mayson_platform_auth_inserted_record
        },
    }
    return res


async def put_products_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProductsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    price: str = raw_data.price

    query = db.query(models.Products)
    query = query.filter(and_(models.Products.id == id))
    products_edited_record = query.first()

    if products_edited_record:
        for key, value in {"id": id, "name": name, "price": price}.items():
            setattr(products_edited_record, key, value)

        db.commit()

        db.refresh(products_edited_record)

        products_edited_record = (
            products_edited_record.to_dict()
            if hasattr(products_edited_record, "to_dict")
            else vars(products_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"products_edited_record": products_edited_record},
    }
    return res


async def put_mayson_request_logger_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutMaysonRequestLoggerId,
):
    id: Union[int, float] = raw_data.id
    ts_utc: datetime.datetime = raw_data.ts_utc
    method: str = raw_data.method
    path: str = raw_data.path
    status_code: Union[int, float] = raw_data.status_code
    duration_ms: float = raw_data.duration_ms
    client_ip: str = raw_data.client_ip
    user_agent: str = raw_data.user_agent
    content_length: Union[int, float] = raw_data.content_length
    style: str = raw_data.style
    message: str = raw_data.message
    query_params: str = raw_data.query_params

    query = db.query(models.MaysonRequestLogger)
    query = query.filter(and_(models.MaysonRequestLogger.id == id))
    mayson_request_logger_edited_record = query.first()

    if mayson_request_logger_edited_record:
        for key, value in {
            "id": id,
            "path": path,
            "style": style,
            "method": method,
            "ts_utc": ts_utc,
            "message": message,
            "client_ip": client_ip,
            "user_agent": user_agent,
            "duration_ms": duration_ms,
            "status_code": status_code,
            "query_params": query_params,
            "content_length": content_length,
        }.items():
            setattr(mayson_request_logger_edited_record, key, value)

        db.commit()

        db.refresh(mayson_request_logger_edited_record)

        mayson_request_logger_edited_record = (
            mayson_request_logger_edited_record.to_dict()
            if hasattr(mayson_request_logger_edited_record, "to_dict")
            else vars(mayson_request_logger_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "mayson_request_logger_edited_record": mayson_request_logger_edited_record
        },
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import datetime
    import jwt

    secret_key = """-----BEGIN PRIVATE KEY-----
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
5SaM/Prgn2/0ENNEgIQIffHD/BTC8ro=
-----END PRIVATE KEY-----
"""
    bs_jwt_payload = {
        "exp": int(datetime.datetime.now(datetime.timezone.utc).timestamp() + 10080),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.MaysonPlatformAuth)
    query = query.filter(and_(models.MaysonPlatformAuth.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_mayson_platform_auth = models.MaysonPlatformAuth(**record_to_be_added)
    db.add(new_mayson_platform_auth)
    db.commit()
    db.refresh(new_mayson_platform_auth)
    post_user_record = new_mayson_platform_auth.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
