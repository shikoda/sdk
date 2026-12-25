from enum import StrEnum


class DesignTemplateIndustriesType0Item(StrEnum):
    AIRPORTS = "airports"
    ATTRACTIONS = "attractions"
    BANKS = "banks"
    BARS = "bars"
    BEAUTY = "beauty"
    CAR_DEALERS = "car-dealers"
    CINEMAS = "cinemas"
    DIY = "diy"
    EDUCATION = "education"
    ELECTRONICS = "electronics"
    FASHION = "fashion"
    FUEL = "fuel"
    GOVERNMENT = "government"
    GROCERY = "grocery"
    GYMS = "gyms"
    HEALTHCARE = "healthcare"
    HOTELS = "hotels"
    MALLS = "malls"
    MANUFACTURING = "manufacturing"
    MUSEUMS = "museums"
    OFFICES = "offices"
    PHARMACIES = "pharmacies"
    PUBLIC_SPACES = "public-spaces"
    REAL_ESTATE = "real-estate"
    RESTAURANTS = "restaurants"
    SPORTS_RETAIL = "sports-retail"
    TRANSPORT = "transport"
    VENUES = "venues"

    def __str__(self) -> str:
        return str(self.value)
