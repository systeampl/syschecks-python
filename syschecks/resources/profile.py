"""Auto-generated resource facade. Do not edit by hand."""
from __future__ import annotations

from syschecks._sdk.models.http_validation_error import HTTPValidationError
from syschecks._sdk.models.user_password_update import UserPasswordUpdate
from syschecks._sdk.models.user_profile_update import UserProfileUpdate
from syschecks._sdk.models.user_response import UserResponse
from .._sdk.api.profile import get_profile as _get_profile
from .._sdk.api.profile import update_password as _update_password
from .._sdk.api.profile import update_profile as _update_profile


class Profile:
    def __init__(self, client) -> None:
        self._client = client

    def get_profile(self) -> UserResponse | None:
        return _get_profile.sync(client=self._client)

    def update_password(self, *, body: UserPasswordUpdate) -> HTTPValidationError | UserResponse | None:
        return _update_password.sync(client=self._client, body=body)

    def update_profile(self, *, body: UserProfileUpdate) -> HTTPValidationError | UserResponse | None:
        return _update_profile.sync(client=self._client, body=body)


class AsyncProfile:
    def __init__(self, client) -> None:
        self._client = client

    async def get_profile(self) -> UserResponse | None:
        return await _get_profile.asyncio(client=self._client)

    async def update_password(self, *, body: UserPasswordUpdate) -> HTTPValidationError | UserResponse | None:
        return await _update_password.asyncio(client=self._client, body=body)

    async def update_profile(self, *, body: UserProfileUpdate) -> HTTPValidationError | UserResponse | None:
        return await _update_profile.asyncio(client=self._client, body=body)
