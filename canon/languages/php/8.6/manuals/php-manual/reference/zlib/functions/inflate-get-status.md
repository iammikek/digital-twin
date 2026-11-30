<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/inflate-get-status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

inflate_get_status

Get decompression status

# Description

    int inflate_get_status(InflateContext $context)

Usually returns either `ZLIB_OK` or `ZLIB_STREAM_END`.

# Parameters

`context`  

# Return Values

Returns decompression status.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `context` expects an `InflateContext` instance now; previously, a `resource` was expected. |
