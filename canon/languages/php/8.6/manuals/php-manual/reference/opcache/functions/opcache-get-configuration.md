<!-- Source: PHP Documentation, php/doc-en, reference/opcache/functions/opcache-get-configuration.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

opcache_get_configuration

Get configuration information about the cache

# Description

    array opcache_get_configuration()

This function returns configuration information about the cache instance

# Parameters

# Return Values

Returns an array of information, including ini, blacklist and version

# Errors/Exceptions

If `opcache.restrict_api` is in use and the current path is in violation of the rule, an E_WARNING will be raised; no status information will be returned.

# See Also

opcache_get_status
