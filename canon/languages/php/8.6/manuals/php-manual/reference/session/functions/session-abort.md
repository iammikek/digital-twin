<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-abort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_abort

Discard session array changes and finish session

# Description

    bool session_abort()

`session_abort` finishes session without saving data. Thus the original values in session data are kept.

# Parameters

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.2.0 | The return type of this function is `bool` now. Formerly, it has been `void`. |

# See Also

`$_SESSION`, The [session.auto_start](#ini.session.auto-start) configuration directive, `session_start`, `session_reset`, `session_commit`
