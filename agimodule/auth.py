"""Key check: does a request carry the module's key?

Its only reason to change: how callers prove who they are.
"""

import hmac


class KeyAuthenticator:
    def __init__(self, key: str):
        self._expected = "Bearer " + key
        self._has_key = bool(key)

    def allows(self, authorization: str) -> bool:
        return self._has_key and hmac.compare_digest(
            (authorization or "").encode(), self._expected.encode())
