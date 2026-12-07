"""Jev's client sends TypeSafe's image header, so image and Box questions are accepted (docs.typesafe.ai/images)."""
import httpx2
import pytest
from typesafe_sdk import Noul, TypeSafeClient

from autopilot.runtime import JEV_HEADERS


def test_jev_headers_turn_on_images():
    assert JEV_HEADERS == {"TypeSafe-Danger-Zone-Images": "true"}


def test_the_header_reaches_the_request():
    seen = {}

    def handler(request):
        seen.update(request.headers)
        return httpx2.Response(500)

    http = httpx2.Client(transport=httpx2.MockTransport(handler))
    client = TypeSafeClient(api_key="test", http_client=http, compression=False, model="jev-1.13.0",
                            headers=JEV_HEADERS)
    with pytest.raises(Exception):
        client.system_one(state="x", questions={"q": Noul(instructions="is it?")})
    assert seen.get("typesafe-danger-zone-images") == "true"
