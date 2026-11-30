<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-setrlimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_setrlimit

Set system resource limits

# Description

    bool posix_setrlimit(int $resource, int $soft_limit, int $hard_limit)

`posix_setrlimit` sets the soft and hard limits for a given system resource.

# Parameters

`resource`  
The [resource limit constant](#posix.constants.setrlimit) corresponding to the limit that is being set.

`soft_limit`  
The soft limit, in whatever unit the resource limit requires, or `POSIX_RLIMIT_INFINITY`.

`hard_limit`  
The hard limit, in whatever unit the resource limit requires, or `POSIX_RLIMIT_INFINITY`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Now throws a ValueError when `hard_limit` or `soft_limit` is lower than -1, or when `soft_limit` is greater than `hard_limit`. |

# See Also

man page SETRLIMIT(2), `posix_getrlimit`
