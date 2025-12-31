from homeassistant.helpers.storage import Store

class EPGStorage:
    def __init__(self, hass):
        self.store = Store(hass, 1, "tvheadend_epg_cache")

    async def load(self):
        return await self.store.async_load() or []

    async def save(self, epg):
        await self.store.async_save(epg)
