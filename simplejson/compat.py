"""Python 3 compatibility shims
"""
import sys

DEFAULT_ENCODING = 'utf-8'

if sys.version_info[0] < 3:
    PY3 = False
    def b(s):
        return s
    try:
        from cStringIO import StringIO
    except ImportError:
        from StringIO import StringIO
    BytesIO = StringIO
    text_type = unicode
    binary_type = str
    string_types = (basestring,)
    integer_types = (int, long)
    unichr = unichr
    reload_module = reload
else:
    PY3 = True
    from importlib import reload as reload_module
    def b(s):
        # Mirror Python 2's byte-string literal behavior by preserving the
        # original 0x00-0xff code points instead of re-encoding as UTF-8.
        return bytes(s, 'latin-1')
    from io import StringIO, BytesIO
    text_type = str
    binary_type = bytes
    string_types = (str,)
    integer_types = (int,)
    unichr = chr

long_type = integer_types[-1]


def safe_text(s, encoding=DEFAULT_ENCODING):
    """Convert bytes-like objects to text_type.

    Returns text_type unchanged. Converts bytes and bytearray
    using the specified encoding. Raises TypeError for
    unconvertible types.
    """
    if isinstance(s, text_type):
        return s
    if isinstance(s, (bytes, bytearray)):
        return s.decode(encoding)
    raise TypeError(
        'expected str or bytes-like object, got %s'
        % type(s).__name__
    )
