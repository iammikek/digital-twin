<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/enabledebug.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::enableDebug

Turn on verbose debugging

# Description

    bool OAuth::enableDebug()

Turns on verbose request information useful for debugging, the debug information is stored in the `debugInfo` member. Alternatively, the `debug` member can be set to a non-`false` value to turn debug on.

# Parameters

# Return Values

`true`

# Changelog

| Version           | Description                                    |
|-------------------|------------------------------------------------|
| PECL oauth 0.99.8 | The `debug` and `debugInfo` members were added |

# See Also

OAuth::disableDebug
