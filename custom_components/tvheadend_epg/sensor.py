from homeassistant.components.sensor import SensorEntity

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data["tvheadend_epg"][entry.entry_id]
    async_add_entities([TVHeadendEPGStatusSensor(coordinator)])

class TVHeadendEPGStatusSensor(SensorEntity):
    _attr_name = "TVHeadend EPG Status"

    def __init__(self, coordinator):
        self.coordinator = coordinator
        self._attr_unique_id = "tvheadend_epg_status"

    @property
    def native_value(self):
        return "ok" if self.coordinator.last_update_success else "error"
