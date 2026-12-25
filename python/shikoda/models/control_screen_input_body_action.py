from enum import StrEnum


class ControlScreenInputBodyAction(StrEnum):
    CURSOR_HIDE = "cursor_hide"
    CURSOR_SHOW = "cursor_show"
    DISPLAY_OFF = "display_off"
    DISPLAY_ON = "display_on"
    FIX = "fix"
    FULLSCREEN_OFF = "fullscreen_off"
    FULLSCREEN_ON = "fullscreen_on"
    LOGS = "logs"
    MUTE = "mute"
    REBOOT = "reboot"
    RELOAD = "reload"
    RESTART_APP = "restart_app"
    SCREENSHOT = "screenshot"
    SET_BRIGHTNESS = "set_brightness"
    SET_VOLUME = "set_volume"
    UNLOCK_BRIGHTNESS = "unlock_brightness"
    UNMUTE = "unmute"
    UPDATE_APP = "update_app"

    def __str__(self) -> str:
        return str(self.value)
