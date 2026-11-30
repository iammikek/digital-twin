<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-get-cookie-params.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_get_cookie_params

Get the session cookie parameters

# Description

    array session_get_cookie_params()

Gets the session cookie parameters.

# Parameters

# Return Values

Returns an array with the current session cookie information, the array contains the following items:

- ["lifetime"](#ini.session.cookie-lifetime) - The lifetime of the cookie in seconds.

- ["path"](#ini.session.cookie-path) - The path where information is stored.

- ["domain"](#ini.session.cookie-domain) - The domain of the cookie.

- ["secure"](#ini.session.cookie-secure) - The cookie should only be sent over secure connections.

- ["partitioned"](#ini.session.cookie-partitioned) - The cookie is marked as Partitioned (CHIPS).

- ["httponly"](#ini.session.cookie-httponly) - The cookie can only be accessed through the HTTP protocol.

- ["samesite"](#ini.session.cookie-samesite) - Controls the cross-domain sending of the cookie.

# Changelog

| Version | Description                                              |
|---------|----------------------------------------------------------|
| 8.5.0   | The "partitioned" entry was added in the returned array. |
| 7.3.0   | The "samesite" entry was added in the returned array.    |

# See Also

[session.cookie_lifetime](#ini.session.cookie-lifetime), [session.cookie_path](#ini.session.cookie-path), [session.cookie_domain](#ini.session.cookie-domain), [session.cookie_secure](#ini.session.cookie-secure), [session.cookie_httponly](#ini.session.cookie-httponly), [session.cookie_partitioned](#ini.session.cookie-partitioned), [session.cookie_samesite](#ini.session.cookie-samesite), `session_set_cookie_params`
