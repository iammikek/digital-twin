<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/settimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::setTimestamp

Set the timestamp

# Description

    mixed OAuth::setTimestamp(string $timestamp)

Sets the OAuth timestamp for subsequent requests.

# Parameters

`timestamp`  
The timestamp.

# Return Values

Returns `true`, unless the `timestamp` is invalid, in which case `false` is returned.

# Changelog

| Version          | Description |
|------------------|-------------|
| PECL oauth 1.0.0 |             |

# See Also

OAuth::setNonce
