from enum import Enum


class ChannelType(str, Enum):
    DISCORD = "discord"
    EMAIL = "email"
    JIRA = "jira"
    MSTEAMS = "msteams"
    OPSGENIE = "opsgenie"
    PAGERDUTY = "pagerduty"
    SLACK = "slack"
    SMS = "sms"
    SMS_PLIVO = "sms_plivo"
    SMS_TELNYX = "sms_telnyx"
    TELEGRAM = "telegram"
    VOICE_PLIVO = "voice_plivo"
    VOICE_TELNYX = "voice_telnyx"
    VOICE_TWILIO = "voice_twilio"
    WEBHOOK = "webhook"
    WHATSAPP = "whatsapp"

    def __str__(self) -> str:
        return str(self.value)
