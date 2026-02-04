"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from textwrap import dedent


# Middleware: Auth Package Middleware
# Slug: auth_package_middleware
async def auth_package_middleware(request: Request) -> Dict[str, Any]:
    """
    Auth Package Middleware
    Generated from middleware ID: mid_cd992de25710450db09207a92ff0ec55
    """
    try:
        # Authorization:Bearer {{token}} = request.headers.get('Authorization')

        import logging
        import os
        import jwt
        from fastapi import HTTPException
        from sqlalchemy import text
        from database import SessionLocal

        # Configure logging
        logger = logging.getLogger(__name__)

        # Define public paths that don't require authentication
        public_paths = [
            "/mayson/auth/user/register",
            "/mayson/auth/user/login",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/metrics",
            "/health",
            "/healthz",
            "/favicon.ico",
        ]

        # Get the request path
        request_path = request.url.path

        # Check if any public path is in the request path
        if any(public_path in request_path for public_path in public_paths):
            logger.debug(f"Skipping authentication for public path: {request_path}")
            return {}

        # Get configuration from environment variables
        auth_package_secret_key = dedent(
            """-----BEGIN PRIVATE KEY-----
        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
        5SaM/Prgn2/0ENNEgIQIffHD/BTC8ro=
        -----END PRIVATE KEY-----
        """
        ).strip()
        auth_package_encryption = os.getenv("AUTH_P_ENCRYPTION", "HS256")
        auth_package_existing_db = (
            os.getenv("AUTH_P_EXISTING_DB", "true").lower() == "true"
        )
        auth_package_table_name = os.getenv("AUTH_P_TABLE_NAME", "mayson_platform_auth")
        auth_package_identity_key = os.getenv("AUTH_P_IDENTITY_KEY", "email")

        # Extract JWT token from Authorization header
        auth_header = request.headers.get("Authorization") or request.headers.get(
            "authorization"
        )

        if not auth_header:
            logger.warning(f"No Authorization header found for {request.url.path}")
            raise HTTPException(status_code=401, detail="Authorization header missing")

        # Extract token from "Bearer <token>" format
        token = None
        if auth_header.startswith("Bearer ") or auth_header.startswith("bearer "):
            token = auth_header[7:]
        else:
            token = auth_header

        try:
            # Decode and verify JWT token
            decoded_token = jwt.decode(
                token, auth_package_secret_key, algorithms=[auth_package_encryption]
            )

            logger.debug(
                f"JWT decoded successfully. Token contains: {list(decoded_token.keys())}"
            )

            # Extract user data from the 'data' field (as per your login service structure)
            if "data" not in decoded_token:
                raise HTTPException(
                    status_code=401,
                    detail="Invalid token structure: 'data' field not found",
                )

            user_data = decoded_token["data"]

            # Validate against database if enabled
            if auth_package_existing_db:
                if auth_package_identity_key not in user_data:
                    raise HTTPException(
                        status_code=401,
                        detail=f"Invalid token: required field '{auth_package_identity_key}' not found in token data",
                    )

                token_value = user_data[auth_package_identity_key]

                # Validate user exists in database
                db = SessionLocal()
                try:
                    query = text(
                        f"SELECT COUNT(*) FROM {auth_package_table_name} WHERE {auth_package_identity_key} = :value"
                    )
                    result = db.execute(query, {"value": token_value})
                    count = result.scalar()

                    if count == 0:
                        logger.warning(f"User {token_value} not found in database")
                        raise HTTPException(
                            status_code=401,
                            detail="Invalid token: user not found or inactive",
                        )

                    logger.debug(f"User {token_value} validated successfully")
                except Exception as e:
                    logger.error(f"Database validation error: {str(e)}")
                    raise HTTPException(
                        status_code=500,
                        detail="Error validating token against database",
                    )
                finally:
                    db.close()

            # Store decoded token in request state for use in route handlers
            request.state.decoded_token = decoded_token
            request.state.token_user_data = user_data
            request.state.token_user = user_data.get(auth_package_identity_key)

            logger.debug(
                f"Token validated successfully for user: {user_data.get(auth_package_identity_key)}"
            )

            return {"user_data": user_data, "decoded_token": decoded_token}

        except jwt.ExpiredSignatureError:
            logger.warning(f"JWT token has expired for {request.url.path}")
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid JWT token for {request.url.path}: {str(e)}")
            raise HTTPException(status_code=401, detail="Invalid token")
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Token validation error: {str(e)}", exc_info=True)
            raise HTTPException(
                status_code=500, detail="Internal server error during authentication"
            )

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_a842087343584997abec3868bf1c604b
    """
    try:

        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """

            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = (
                os.getenv("CORS_EXPOSED_HEADERS", "").split(",")
                if os.getenv("CORS_EXPOSED_HEADERS")
                else []
            )
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))

            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def platform_auth_authentication_middleware_group_dependency(
    request: Request,
) -> Dict[str, Any]:
    """
    Dependency function for middleware group: platform_auth_authentication_middleware_group
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute auth_package_middleware
    middleware_result = await auth_package_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute cors_middleware
    middleware_result = await cors_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
