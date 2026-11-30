<!-- Source: PHP Documentation, php/doc-en, reference/opcache/functions/opcache-is-script-cached-in-file-cache.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

opcache_is_script_cached_in_file_cache

Tells whether a script is cached in OPCache file cache

# Description

    bool opcache_is_script_cached_in_file_cache(string $filename)

This function checks if a PHP script has been cached in OPCache. This can be used to more easily detect the "warming" of the cache for a particular script. This function only checks file cache, not in-memory cache. In order to check in-memory cache, use `opcache_is_script_cached`.

# Parameters

`filename`  
The path to the PHP script to be checked.

# Return Values

Returns `true` if `filename` is cached in OPCache, `false` otherwise.

# See Also

opcache_compile_file

opcache_is_script_cached
