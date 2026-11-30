<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionhandlerinterface/gc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionHandlerInterface::gc

Cleanup old sessions

# Description

    int SessionHandlerInterface::gc(int $max_lifetime)

Cleans up expired sessions. Called by `session_start`, based on [session.gc_divisor](#ini.session.gc-divisor), [session.gc_probability](#ini.session.gc-probability) and [session.gc_maxlifetime](#ini.session.gc-maxlifetime) settings.

# Parameters

`max_lifetime`  
Sessions that have not updated for the last `max_lifetime` seconds will be removed.

# Return Values

Returns the number of deleted sessions on success, . Note this value is returned internally to PHP for processing.

# Changelog

| Version | Description                                                     |
|---------|-----------------------------------------------------------------|
| 7.1.0   | Prior to this version, the function returned `true` on success. |
