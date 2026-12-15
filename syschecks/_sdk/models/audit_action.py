from enum import Enum


class AuditAction(str, Enum):
    ACCOUNT_DELETE = "account.delete"
    ADMIN_GEO_LOCATION_UPDATE = "admin.geo_location_update"
    ADMIN_IMPERSONATE = "admin.impersonate"
    ADMIN_USER_DELETE = "admin.user_delete"
    ADMIN_USER_UPDATE = "admin.user_update"
    AGENT_REGISTRATION_TOKEN_CREATE = "agent.registration_token_create"
    AUTH_LOGIN = "auth.login"
    AUTH_LOGOUT = "auth.logout"
    AUTH_PASSWORD_CHANGE = "auth.password_change"
    CHANNEL_CREATE = "channel.create"
    CHANNEL_DELETE = "channel.delete"
    CHANNEL_UPDATE = "channel.update"
    CHECK_CREATE = "check.create"
    CHECK_DELETE = "check.delete"
    CHECK_PAUSE = "check.pause"
    CHECK_RESUME = "check.resume"
    CHECK_UPDATE = "check.update"
    IMPORT_APPLY = "import.apply"
    IMPORT_REVEAL_KEYS = "import.reveal_keys"
    IMPORT_SCAN = "import.scan"
    INBOUND_KEY_CREATE = "inbound.key_create"
    INBOUND_KEY_REVOKE = "inbound.key_revoke"
    INCIDENT_ACKNOWLEDGE = "incident.acknowledge"
    MAINTENANCE_CREATE = "maintenance.create"
    MAINTENANCE_DELETE = "maintenance.delete"
    MAINTENANCE_UPDATE = "maintenance.update"
    MEMBER_INVITE = "member.invite"
    MEMBER_JOIN = "member.join"
    MEMBER_LEAVE = "member.leave"
    MEMBER_REMOVE = "member.remove"
    MEMBER_ROLE_CHANGE = "member.role_change"
    ORG_CREATE = "org.create"
    ORG_DELETE = "org.delete"
    ORG_PLAN_CHANGE = "org.plan_change"
    ORG_TRANSFER_CANCEL = "org.transfer_cancel"
    ORG_TRANSFER_COMPLETE = "org.transfer_complete"
    ORG_TRANSFER_REQUEST = "org.transfer_request"
    ORG_UPDATE = "org.update"
    PROJECT_CREATE = "project.create"
    PROJECT_DELETE = "project.delete"
    PROJECT_MEMBER_ADD = "project.member_add"
    PROJECT_MEMBER_REMOVE = "project.member_remove"
    PROJECT_MEMBER_ROLE_CHANGE = "project.member_role_change"
    PROJECT_UPDATE = "project.update"
    STATUS_PAGE_CREATE = "status_page.create"
    STATUS_PAGE_DELETE = "status_page.delete"
    STATUS_PAGE_UPDATE = "status_page.update"
    TEAM_CREATE = "team.create"
    TEAM_DELETE = "team.delete"
    TEAM_MEMBER_ADD = "team.member_add"
    TEAM_MEMBER_REMOVE = "team.member_remove"
    TEAM_MEMBER_ROLE_CHANGE = "team.member_role_change"
    TEAM_UPDATE = "team.update"
    USER_SUPPORT_ACTION = "user.support_action"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "AuditAction | None":
        # Tolerant parsing: a value the server added after this SDK was generated becomes a
        # pseudo-member (name == value) instead of raising ValueError, so older clients keep
        # working. It compares equal to its string and is cached, so the same value maps to
        # the same object; it is not listed by iteration or __members__.
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return cls._value2member_map_.setdefault(value, member)
