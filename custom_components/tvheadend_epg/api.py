import aiohttp
import async_timeout

class TVHeadendAPI:
    def __init__(self, host, port, username, password):
        self.base_url = f"http://{host}:{port}"
        self.auth = aiohttp.BasicAuth(username, password)

    async def fetch_epg(self):
        url = f"{self.base_url}/api/epg/events/grid"
        params = {
            "limit": 500,
            "mode": "now"
        }

        async with aiohttp.ClientSession(auth=self.auth) as session:
            async with async_timeout.timeout(15):
                async with session.get(url, params=params) as resp:
                    resp.raise_for_status()
                    data = await resp.json()
                    return data.get("entries", [])
