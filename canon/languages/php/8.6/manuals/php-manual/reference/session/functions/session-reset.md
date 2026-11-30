<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-reset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_reset

Re-initialize session array with original values

# Description

    bool session_reset()

`session_reset` reinitializes a session with original values stored in session storage. This function requires an active session and discards changes in \$\_SESSION.

# Parameters

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.2.0 | The return type of this function is `bool` now. Formerly, it has been `void`. |

# See Also

`$_SESSION`, The [session.auto_start](#ini.session.auto-start) configuration directive, `session_start`, `session_abort`, `session_commit`
