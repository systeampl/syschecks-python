"""Auto-generated. Do not edit by hand."""
from __future__ import annotations

from ._sdk.client import AuthenticatedClient
from .resources.action_items import ActionItems
from .resources.change_events import ChangeEvents
from .resources.checks import Checks
from .resources.cloud_status import CloudStatus
from .resources.contact_methods import ContactMethods
from .resources.events import Events
from .resources.incident_analytics import IncidentAnalytics
from .resources.incidents import Incidents
from .resources.lifecycle import Lifecycle
from .resources.maintenance import Maintenance
from .resources.metrics import Metrics
from .resources.notification_channels import NotificationChannels
from .resources.oncall import Oncall
from .resources.organizations import Organizations
from .resources.playbooks import Playbooks
from .resources.postmortems import Postmortems
from .resources.profile import Profile
from .resources.reports import Reports
from .resources.services import Services
from .resources.status_pages import StatusPages
from .resources.teams import Teams
from .resources.war_rooms import WarRooms


class SyschecksClient:
    """Fluent client for the Syschecks API.

    Example::

        sc = SyschecksClient(base_url="https://api.syschecks.com", token="...")
        sc.checks.list_checks()
    """

    def __init__(self, *, base_url: str, token: str, **kwargs) -> None:
        self._client = AuthenticatedClient(base_url=base_url, token=token, **kwargs)
        self.action_items = ActionItems(self._client)
        self.change_events = ChangeEvents(self._client)
        self.checks = Checks(self._client)
        self.cloud_status = CloudStatus(self._client)
        self.contact_methods = ContactMethods(self._client)
        self.events = Events(self._client)
        self.incident_analytics = IncidentAnalytics(self._client)
        self.incidents = Incidents(self._client)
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
