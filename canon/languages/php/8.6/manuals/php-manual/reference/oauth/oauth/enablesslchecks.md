<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/enablesslchecks.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::enableSSLChecks

Turn on SSL checks

# Description

    bool OAuth::enableSSLChecks()

Turns on the usual SSL peer certificate and host checks (enabled by default). Alternatively, the [sslChecks](#oauth.props.sslchecks) property can be set to a non-`false` value to turn SSL checks on.

# Parameters

# Return Values

`true`

# Changelog

| Version           | Description                      |
|-------------------|----------------------------------|
| PECL oauth 0.99.8 | The `sslChecks` member was added |

# See Also

OAuth::disableSSLChecks
