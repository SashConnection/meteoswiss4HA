"""Base entity for MeteoSwiss Complete For HA."""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.update_coordinator import (
    CoordinatorEntity,
    DataUpdateCoordinator,
)

from .const import ATTRIBUTION, DOMAIN, MANUFACTURER
from .coordinator import MeteoSwissConfigEntry


# Long or constantly changing attributes: shown live, not written to the history database.
UNRECORDED_ATTRIBUTES = frozenset(
    {
        "forecast", "escape_forecast", "hourly", "timeline", "stations", "upcoming", "measurements", "limits",
        "description", "instruction", "problems", "radar_time", "forecast_time", "forecast_reference_time",
        "measured_at", "icons_url", "source",
        "description_de", "description_fr", "description_it", "description_en",
    }
)


class MeteoSwissEntity[_CoordinatorT: DataUpdateCoordinator](
    CoordinatorEntity[_CoordinatorT]
):
    """Common attributes for all MeteoSwiss entities."""

    _attr_attribution = ATTRIBUTION
    _attr_has_entity_name = True
    _unrecorded_attributes = UNRECORDED_ATTRIBUTES

    def __init__(self, coordinator: _CoordinatorT, entry: MeteoSwissConfigEntry) -> None:
        """Initialize the entity and attach it to the location device."""
        super().__init__(coordinator)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
            manufacturer=MANUFACTURER,
            model="Open Data",
            entry_type=DeviceEntryType.SERVICE,
            configuration_url="https://opendatadocs.meteoswiss.ch/",
        )
