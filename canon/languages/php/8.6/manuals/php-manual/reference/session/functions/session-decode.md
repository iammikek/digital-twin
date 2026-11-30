<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-decode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_decode

Decodes session data from a session encoded string

# Description

    bool session_decode(string $data)

`session_decode` decodes the serialized session data provided in `data`, and populates the \$\_SESSION superglobal with the result.

By default, the unserialization method used is internal to PHP, and is not the same as `unserialize`. The serialization method can be set using [session.serialize_handler](#ini.session.serialize-handler).

# Parameters

`data`  
The encoded data to be stored.

# Return Values

# See Also

`session_encode`, [session.serialize_handler](#ini.session.serialize-handler)
