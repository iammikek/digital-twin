<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/disablesslchecks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::disableSSLChecks

Turn off SSL checks

# Description

    bool OAuth::disableSSLChecks()

Turns off the usual SSL peer certificate and host checks, this is not for production environments. Alternatively, the `sslChecks` member can be set to `false` to turn SSL checks off.

# Parameters

# Return Values

`true`

# Changelog

| Version           | Description                      |
|-------------------|----------------------------------|
| PECL oauth 0.99.8 | The `sslChecks` member was added |

# See Also

OAuth::enableSSLChecks
