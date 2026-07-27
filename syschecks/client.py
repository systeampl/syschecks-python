"""Auto-generated. Do not edit by hand."""
from __future__ import annotations

from ._sdk.client import AuthenticatedClient
from .resources.action_items import ActionItems, AsyncActionItems
from .resources.change_events import ChangeEvents, AsyncChangeEvents
from .resources.checks import Checks, AsyncChecks
from .resources.cloud_status import CloudStatus, AsyncCloudStatus
from .resources.contact_methods import ContactMethods, AsyncContactMethods
from .resources.events import Events, AsyncEvents
from .resources.incident_analytics import IncidentAnalytics, AsyncIncidentAnalytics
from .resources.incidents import Incidents, AsyncIncidents
from .resources.integration_keys import IntegrationKeys, AsyncIntegrationKeys
from .resources.lifecycle import Lifecycle, AsyncLifecycle
from .resources.maintenance import Maintenance, AsyncMaintenance
from .resources.metrics import Metrics, AsyncMetrics
from .resources.notification_channels import NotificationChannels, AsyncNotificationChannels
from .resources.oncall import Oncall, AsyncOncall
from .resources.organizations import Organizations, AsyncOrganizations
from .resources.playbooks import Playbooks, AsyncPlaybooks
from .resources.postmortems import Postmortems, AsyncPostmortems
from .resources.profile import Profile, AsyncProfile
from .resources.reports import Reports, AsyncReports
from .resources.services import Services, AsyncServices
from .resources.status_pages import StatusPages, AsyncStatusPages
from .resources.teams import Teams, AsyncTeams
from .resources.war_rooms import WarRooms, AsyncWarRooms


class SyschecksClient:
    """Fluent, typed client for the Syschecks API.

    Example::

        sc = SyschecksClient(base_url="https://api.syschecks.com", token="sk_...")
        sc.checks.list_checks()

    On an unexpected HTTP status the underlying call raises ``SyschecksError``.
    Pass ``raise_on_unexpected_status=False`` to opt out, or ``timeout=`` /
    ``httpx_args=`` to tune the transport.
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: str,
        raise_on_unexpected_status: bool = True,
        **kwargs,
    ) -> None:
        self._client = AuthenticatedClient(
            base_url=base_url,
            token=token,
            raise_on_unexpected_status=raise_on_unexpected_status,
            **kwargs,
        )
        self.action_items = ActionItems(self._client)
        self.change_events = ChangeEvents(self._client)
        self.checks = Checks(self._client)
        self.cloud_status = CloudStatus(self._client)
        self.contact_methods = ContactMethods(self._client)
        self.events = Events(self._client)
        self.incident_analytics = IncidentAnalytics(self._client)
        self.incidents = Incidents(self._client)
        self.integration_keys = IntegrationKeys(self._client)
        self.lifecycle = Lifecycle(self._client)
        self.maintenance = Maintenance(self._client)
        self.metrics = Metrics(self._client)
        self.notification_channels = NotificationChannels(self._client)
        self.oncall = Oncall(self._client)
        self.organizations = Organizations(self._client)
        self.playbooks = Playbooks(self._client)
        self.postmortems = Postmortems(self._client)
        self.profile = Profile(self._client)
        self.reports = Reports(self._client)
        self.services = Services(self._client)
        self.status_pages = StatusPages(self._client)
        self.teams = Teams(self._client)
        self.war_rooms = WarRooms(self._client)


class AsyncSyschecksClient:
    """Async counterpart of :class:`SyschecksClient` -- every method is awaitable.

    Example::

        async with AsyncSyschecksClient(base_url="...", token="sk_...") as sc:
            await sc.checks.list_checks()
    """

    def __init__(
        self,
        *,
        base_url: str,
        token: str,
        raise_on_unexpected_status: bool = True,
        **kwargs,
    ) -> None:
        self._client = AuthenticatedClient(
            base_url=base_url,
            token=token,
            raise_on_unexpected_status=raise_on_unexpected_status,
            **kwargs,
        )
        self.action_items = AsyncActionItems(self._client)
        self.change_events = AsyncChangeEvents(self._client)
        self.checks = AsyncChecks(self._client)
        self.cloud_status = AsyncCloudStatus(self._client)
        self.contact_methods = AsyncContactMethods(self._client)
        self.events = AsyncEvents(self._client)
        self.incident_analytics = AsyncIncidentAnalytics(self._client)
        self.incidents = AsyncIncidents(self._client)
        self.integration_keys = AsyncIntegrationKeys(self._client)
        self.lifecycle = AsyncLifecycle(self._client)
        self.maintenance = AsyncMaintenance(self._client)
        self.metrics = AsyncMetrics(self._client)
        self.notification_channels = AsyncNotificationChannels(self._client)
        self.oncall = AsyncOncall(self._client)
        self.organizations = AsyncOrganizations(self._client)
        self.playbooks = AsyncPlaybooks(self._client)
        self.postmortems = AsyncPostmortems(self._client)
        self.profile = AsyncProfile(self._client)
        self.reports = AsyncReports(self._client)
        self.services = AsyncServices(self._client)
        self.status_pages = AsyncStatusPages(self._client)
        self.teams = AsyncTeams(self._client)
        self.war_rooms = AsyncWarRooms(self._client)

    async def __aenter__(self) -> "AsyncSyschecksClient":
        await self._client.__aenter__()
        return self

    async def __aexit__(self, *exc) -> None:
        await self._client.__aexit__(*exc)
