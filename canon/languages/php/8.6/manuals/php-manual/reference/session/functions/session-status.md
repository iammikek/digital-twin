<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_status

Returns the current session status

# Description

    int session_status()

`session_status` is used to return the current session status.

# Parameters

# Return Values

- `PHP_SESSION_DISABLED` if sessions are disabled.

- `PHP_SESSION_NONE` if sessions are enabled, but none exists.

- `PHP_SESSION_ACTIVE` if sessions are enabled, and one exists.

# See Also

session_start
