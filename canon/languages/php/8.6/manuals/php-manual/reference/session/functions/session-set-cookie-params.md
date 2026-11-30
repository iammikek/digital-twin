<!-- Source: PHP Documentation, php/doc-en, reference/session/functions/session-set-cookie-params.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

session_set_cookie_params

Set the session cookie parameters

# Description

    bool session_set_cookie_params(int $lifetime_or_options, [string $path = null], [string $domain = null], [bool $secure = null], [bool $httponly = null])

Alternative signature available as of PHP 7.3.0:

    bool session_set_cookie_params(array $lifetime_or_options)

Set cookie parameters defined in the `php.ini` file. The effect of this function only lasts for the duration of the script. Thus, you need to call `session_set_cookie_params` for every request and before `session_start` is called.

This function updates the runtime ini values of the corresponding PHP ini configuration keys which can be retrieved with the `ini_get`.

# Parameters

`lifetime_or_options`  
When using the first signature, [lifetime](#ini.session.cookie-lifetime) of the session cookie, defined in seconds.

When using the second signature, an associative `array` which may have any of the keys `lifetime`, `path`, `domain`, `secure`, `httponly`, `partitioned` and `samesite`. The values have the same meaning as described for the parameters with the same name. The value of the `samesite` element must be `Lax`, `Strict`, `None`, or an empty string. If any of the allowed options are not given, their default values are the same as the default values of the explicit parameters. If the `samesite` element is omitted, the value of [session.cookie_samesite](#ini.session.cookie-samesite) is used.

`path`  
[Path](#ini.session.cookie-path) on the domain where the cookie will work. Use a single slash ('/') for all paths on the domain.

`domain`  
Cookie [domain](#ini.session.cookie-domain), for example 'www.php.net'. To make cookies visible on all subdomains then the domain must be prefixed with a dot like '.php.net'.

`secure`  
If `true` cookie will only be sent over [secure](#ini.session.cookie-secure) connections.

`httponly`  
If set to `true` then PHP will attempt to send the [httponly](#ini.session.cookie-httponly) flag when setting the session cookie.

# Return Values

# Errors/Exceptions

Throws a ValueError if `lifetime_or_options` is an `array` and any of `path`, `domain`, `secure` or `httponly` is not `null`.

Throws a ValueError if `lifetime_or_options` is an `array` that does not contain any valid key.

# Changelog

| Version | Description |
|----|----|
| 8.6.0 | Passing a `samesite` value other than `Lax`, `Strict`, `None` or an empty string now emits an `E_WARNING` and the function returns `false`. |
| 8.5.0 | The "partitioned" entry was added in the `lifetime_or_options` array. If set to `true`, the cookie will be marked as Partitioned (CHIPS). |
| 8.0.0 | `path`, `domain`, `secure` and `httponly` are nullable now. |
| 8.0.0 | Now throws a ValueError if `lifetime_or_options` is an `array` and other arguments are not `null`, or if the `array` contains no valid key. Previously, an `E_WARNING` was emitted and `false` was returned. |
| 7.3.0 | An alternative signature supporting an `lifetime_or_options` `array` has been added. This signature supports also setting of the SameSite cookie attribute. |
| 7.2.0 | Formerly the function returned `void`. |

# See Also

[session.cookie_lifetime](#ini.session.cookie-lifetime), [session.cookie_path](#ini.session.cookie-path), [session.cookie_domain](#ini.session.cookie-domain), [session.cookie_secure](#ini.session.cookie-secure), [session.cookie_httponly](#ini.session.cookie-httponly), [session.cookie_partitioned](#ini.session.cookie-partitioned), [session.cookie_samesite](#ini.session.cookie-samesite), `session_get_cookie_params`
