#!/usr/bin/env python3
"""Extract domain indicators from a MISP event fixture.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"Event":{"id":42,"info":"phishing","Attribute":[{"type":"domain","value":"bad.example.test"}]}}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    event = data["Event"]
    indicators = [a["value"] for a in event.get("Attribute", []) if a.get("type") == "domain"]
    return {"event_id": event["id"], "info": event.get("info", ""), "indicators": indicators}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
