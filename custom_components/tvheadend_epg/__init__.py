from .const import DOMAIN, PLATFORMS
from .api import TVHeadendAPI
from .storage import EPGStorage
from .coordinator import TVHeadendEPGCoordinator

async def async_setup_entry(hass, entry):
    api = TVHeadendAPI(
        entry.data["host"],
        entry.data["port"],
        entry.data["username"],
        entry.data["password"]
    )

    storage = EPGStorage(hass)
    coordinator = TVHeadendEPGCoordinator(hass, api, storage)

    await coordinator.async_config_entry_first_refresh()

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator

    async def handle_refresh(call):
        await coordinator.async_request_refresh()

    hass.services.async_register(DOMAIN, "refresh_epg", handle_refresh)

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True

async def async_unload_entry(hass, entry):
    hass.services.async_remove(DOMAIN, "refresh_epg")
    await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    hass.data[DOMAIN].pop(entry.entry_id)
    return True
