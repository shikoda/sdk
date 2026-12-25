from enum import StrEnum


class DesignTemplateCategory(StrEnum):
    EVENTS = "events"
    MENUS = "menus"
    NOTICES = "notices"
    PROMOTIONS = "promotions"
    SCHEDULES = "schedules"
    WAYFINDING = "wayfinding"
    WELCOME = "welcome"
    WORKPLACE = "workplace"

    def __str__(self) -> str:
        return str(self.value)
