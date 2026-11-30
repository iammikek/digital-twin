<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/setrawcookie.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

setrawcookie

Send a cookie without urlencoding the cookie value

# Description

    bool setrawcookie(string $name, [string $value], [int $expires_or_options = 0], [string $path], [string $domain], [bool $secure = false], [bool $httponly = false])

Alternative signature available as of PHP 7.3.0 (not supported with named parameters):

    bool setrawcookie(string $name, [string $value], [array $options = []])

`setrawcookie` is exactly the same as `setcookie` except that the cookie value will not be automatically urlencoded when sent to the browser.

# Parameters

For parameter information, see the `setcookie` documentation.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The "partitioned" entry was added in the `options` array. If set to `true`, the cookie will be marked as Partitioned (CHIPS). |
| 7.3.0 | An alternative signature supporting an `options` array has been added. This signature supports also setting of the SameSite cookie attribute. |

# See Also

`setcookie`
