"""Public request/response models for the Syschecks SDK."""
from ._sdk.models import *  # noqa: F401,F403
from ._sdk.models import MaintenanceWindowOut
from ._sdk.models import __all__ as _sdk_all

# Deprecated alias kept for source compatibility after the backend renamed
# MaintenanceWindowResponse to MaintenanceWindowOut.
MaintenanceWindowResponse = MaintenanceWindowOut

__all__ = [*_sdk_all, "MaintenanceWindowResponse"]
