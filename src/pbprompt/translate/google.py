"""Google Translate back-end via the unofficial public JSON endpoint.

No API key required.  ``deep-translator`` is deliberately not used here: it
scrapes the ``translate.google.com/m`` web page, which Google now redirects to
a CAPTCHA, reported as a misleading "too many requests" error.
This is an unofficial integration; it may break if Google changes its API.
"""

from __future__ import annotations

import requests

from pbprompt.translate.base import BaseTranslator

_GOOGLE_URL = "https://translate.googleapis.com/translate_a/single"
_TIMEOUT = 15  # seconds


class GoogleTranslator(BaseTranslator):
    """Free, unofficial Google Translate JSON API.

    No API key required.  Suitable for moderate volumes; for high-volume
    production use consider the official Google Cloud Translation API.

    Example
    -------
        translator = GoogleTranslator()
        english = translator.to_english("Bonjour", source_language="fr")
    """

    def _do_translate(self, text: str, source: str, target: str) -> str:
        if source == target:
            return text
        # The text goes in the POST body: prompts may exceed URL length limits.
        resp = requests.post(
            _GOOGLE_URL,
            params={"client": "gtx", "sl": source, "tl": target, "dt": "t"},
            data={"q": text},
            timeout=_TIMEOUT,
        )
        resp.raise_for_status()
        # Response layout: [[[translated, original, ...], ...], ...],
        # with one inner list per sentence.
        payload = resp.json()
        segments = (payload[0] if payload else None) or []
        result = "".join(segment[0] for segment in segments if segment[0])
        if not result:
            raise ValueError("Empty translation response from Google Translate.")
        return result
