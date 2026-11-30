<!-- Source: PHP Documentation, php/doc-en, reference/memcache/memcache/getstats.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcache::getStats

memcache_get_stats

Get statistics of the server

# Description

    array Memcache::getStats([string $type], [int $slabid], [int $limit = 100])

    array memcache_get_stats(Memcache $memcache, [string $type], [int $slabid], [int $limit = 100])

`Memcache::getStats` returns an associative array with server's statistics. Array keys correspond to stats parameters and values to parameter's values.

# Parameters

`type`  
The type of statistics to fetch. Valid values are {reset, malloc, maps, cachedump, slabs, items, sizes}. According to the memcached protocol spec these additional arguments "are subject to change for the convenience of memcache developers".

`slabid`  
Used in conjunction with `type` set to cachedump to identify the slab to dump from. The cachedump command ties up the server and is strictly to be used for debugging purposes.

`limit`  
Used in conjunction with `type` set to cachedump to limit the number of entries to dump.

# Return Values

Returns an associative array of server statistics.

# See Also

Memcache::getVersion

Memcache::getExtendedStats
