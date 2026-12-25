from enum import StrEnum


class ScreenControlsType0Item(StrEnum):
    BRIGHTNESS = "brightness"
    CURSOR = "cursor"
    DISPLAY_POWER = "display_power"
    FIX = "fix"
    FULLSCREEN = "fullscreen"
    LOGS = "logs"
    MUTE = "mute"
    REBOOT = "reboot"
    RELOAD = "reload"
    RESTART_APP = "restart_app"
    SCREENSHOT = "screenshot"
    UPDATE = "update"
    VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)
