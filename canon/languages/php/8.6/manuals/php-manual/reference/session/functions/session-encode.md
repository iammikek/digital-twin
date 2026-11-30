<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-encode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_encode

Encodes the current session data as a session encoded string

# Description

    string session_encode()

`session_encode` returns a serialized string of the contents of the current session data stored in the \$\_SESSION superglobal.

By default, the serialization method used is internal to PHP, and is not the same as `serialize`. The serialization method can be set using [session.serialize_handler](#ini.session.serialize-handler).

# Parameters

# Return Values

Returns the contents of the current session encoded, .

# Changelog

| Version | Description                                                      |
|---------|------------------------------------------------------------------|
| 8.6.0   | Returns an empty string instead of `false` for an empty session. |

# Notes

> [!WARNING]
> Must call `session_start` before using `session_encode`.

# See Also

`session_decode`, [session.serialize_handler](#ini.session.serialize-handler)
