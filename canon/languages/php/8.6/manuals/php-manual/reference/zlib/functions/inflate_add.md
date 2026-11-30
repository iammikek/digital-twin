<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/inflate_add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

inflate_add

Incrementally inflate encoded data

# Description

    string inflate_add(InflateContext $context, string $data, [int $flush_mode = ZLIB_SYNC_FLUSH])

Incrementally inflates encoded data in the specified `context`.

Limitation: header information from GZIP compressed data are not made available.

# Parameters

`context`  
A context created with `inflate_init`.

`data`  
A chunk of compressed data.

`flush_mode`  
One of `ZLIB_BLOCK`, `ZLIB_NO_FLUSH`, `ZLIB_PARTIAL_FLUSH`, `ZLIB_SYNC_FLUSH` (default), `ZLIB_FULL_FLUSH`, `ZLIB_FINISH`. Normally you will want to set `ZLIB_NO_FLUSH` to maximize compression, and `ZLIB_FINISH` to terminate with the last chunk of data. See the [zlib manual](https://www.zlib.net/manual.html) for a detailed description of these constants.

# Return Values

Returns a chunk of uncompressed data, .

# Errors/Exceptions

If invalid parameters are given, inflating the data requires a preset dictionary, but none is specified, the compressed stream is corrupt or has an invalid checksum, an error of level `E_WARNING` is generated.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `context` expects an `InflateContext` instance now; previously, a `resource` was expected. |

# See Also

inflate_init
