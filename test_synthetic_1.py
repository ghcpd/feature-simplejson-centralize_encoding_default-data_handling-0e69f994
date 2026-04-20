"""Test that the compat byte helper produces correct byte sequences
for JSON decoding of non-ASCII content.
"""
import simplejson as json
from simplejson.compat import b


def test_compat_b_bytes_decode_non_ascii():
    """Verify that b() constructs correct byte sequences for UTF-8 encoded
    JSON containing non-ASCII characters, and that those bytes decode
    properly through the JSON decoder.
    """
    # b('\xe2\x82\xac') should produce the raw bytes b'\xe2\x82\xac'
    # which is the UTF-8 encoding of U+20AC (Euro sign).
    data = b('"\xe2\x82\xac"')
    result = json.loads(data)
    assert result == '\u20ac', (
        "Expected Euro sign U+20AC, got %r" % result
    )
