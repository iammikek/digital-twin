<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/deflate_add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

deflate_add

Incrementally deflate data

# Description

    string deflate_add(DeflateContext $context, string $data, [int $flush_mode = ZLIB_SYNC_FLUSH])

Incrementally deflates data in the specified context.

# Parameters

`context`  
A context created with `deflate_init`.

`data`  
A chunk of data to compress.

`flush_mode`  
One of `ZLIB_BLOCK`, `ZLIB_NO_FLUSH`, `ZLIB_PARTIAL_FLUSH`, `ZLIB_SYNC_FLUSH` (default), `ZLIB_FULL_FLUSH`, `ZLIB_FINISH`. Normally you will want to set `ZLIB_NO_FLUSH` to maximize compression, and `ZLIB_FINISH` to terminate with the last chunk of data. See the [zlib manual](https://www.zlib.net/manual.html) for a detailed description of these constants.

# Return Values

Returns a chunk of compressed data, .

# Errors/Exceptions

Throws a ValueError if `flush_mode` is not one of the constants listed above.

If the data cannot be compressed, an `E_WARNING` is raised and `false` is returned.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `flush_mode` is invalid. Previously, an `E_WARNING` was raised and `false` was returned. |
| 8.0.0 | `context` expects a `DeflateContext` instance now; previously, a `resource` was expected. |

# See Also

deflate_init
