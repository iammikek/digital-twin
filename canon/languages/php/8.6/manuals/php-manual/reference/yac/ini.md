<!-- Source: PHP Documentation, php/doc-en, reference/yac/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [yac.compress_threshold](#ini.yac.compress-threshold) | 4K | `INI_SYSTEM` |  |
| [yac.debug](#ini.yac.debug) | 0 | `INI_ALL` |  |
| [yac.enable](#ini.yac.enable) | 1 | `INI_SYSTEM` |  |
| [yac.enable_cli](#ini.yac.enable-cli) | 0 | `INI_SYSTEM` |  |
| [yac.keys_memory_size](#ini.yac.keys-memory-size) | 8M | `INI_SYSTEM` |  |
| [yac.serializer](#ini.yac.serializer) | php | `INI_SYSTEM` |  |
| [yac.values_memory_size](#ini.yac.values-memory-size) | 64M | `INI_SYSTEM` |  |

Yac Configure Options

`yac.compress_threshold` `int`  
Serialized values larger than this number of bytes are compressed (with LZ4, since Yac 2.4.0) before being stored. Values above the `1M` stored entry limit (`YAC_MAX_RAW_COMPRESSED_LEN`) are always compressed regardless of this setting, because they cannot be stored uncompressed. The default of `4K` enables compression; `-1` disables it for values below the stored entry limit, and other positive values are clamped to the `1024`..`1M` range. Compressing large values saves shared memory at the cost of some CPU on both store and retrieve.

`yac.debug` `int`  
Reserved for debugging. As of Yac 2.4.0 this directive is registered but has no effect.

`yac.enable` `int`  
Whether Yac is enabled. If disabled, creating a `Yac` instance throws an exception.

`yac.enable_cli` `int`  
Whether Yac is enabled when running under the `CLI` SAPI. It is disabled by default because command line scripts usually start and stop immediately, and the shared memory segment would be created for nothing.

`yac.keys_memory_size` `string`  
Amount of shared memory for the table of keys. It caps how many entries can exist at once — the default of `8M` gives around 65,536 entries. Raise this when the hit rate drops and `kicks` climb; see [???](#yac.memory-management) for how a full table behaves and when that actually matters.

`yac.values_memory_size` `string`  
Amount of shared memory for storing values. Values are allocated in a bump allocator over segments of 4M each; when no segment has room for a new value, an allocator cursor wraps and the oldest values are silently overwritten ("recycled"). Their reads then degrade to misses, detected by an integrity guard. Enlarge this if `recycles` climb while slots still have room, or enable [yac.compress_threshold](#ini.yac.compress-threshold) to shrink large payloads. See [???](#yac.memory-management).

`yac.serializer` `string`  
Serializer used to turn arbitrary PHP values into bytes before storing them. Allowed values are `php` (the default), `json`, `igbinary` and `msgpack`. The latter three require the extension to be built with the corresponding support. Binary serializers such as `igbinary` and `msgpack` are typically faster and produce smaller payloads than `php`.
