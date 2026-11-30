<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-unset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_unset

Free all session variables

# Description

    bool session_unset()

The `session_unset` function frees all session variables currently registered.

# Parameters

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.2.0 | The return type of this function is `bool` now. Formerly, it has been `void`. |

# Notes

> [!NOTE]
> If `$_SESSION` is used, use `unset` to unregister a session variable, i.e. `unset($_SESSION['varname']);`.

> [!CAUTION]
> Do NOT unset the whole `$_SESSION` with `unset($_SESSION)` as this will disable the registering of session variables through the `$_SESSION` superglobal.

> [!NOTE]
> The use of `session_unset` is identical to `$_SESSION = []`.

> [!CAUTION]
> This function works only if a session is active. It will not clear the `$_SESSION` array if the session has not been started yet or has already been destroyed. Use `$_SESSION = []` to unset all session variables even if the session is not active.
