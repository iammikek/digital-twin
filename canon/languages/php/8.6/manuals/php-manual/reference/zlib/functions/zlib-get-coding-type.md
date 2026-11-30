<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/zlib-get-coding-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zlib_get_coding_type

Returns the coding type used for output compression

# Description

    string zlib_get_coding_type()

Returns the coding type used for output compression. It is chosen from the `Accept-Encoding` request header: when [zlib.output_compression](#ini.zlib.output-compression) is enabled (at request start or with `ini_set`), or the first time `ob_gzhandler` runs.

# Parameters

# Return Values

Returns `"gzip"` if the `Accept-Encoding` request header contains `gzip`, otherwise `"deflate"` if it contains `deflate`. Returns `false` if no coding type has been chosen yet, for instance because output compression is not enabled or the header contains neither.

# See Also

The [zlib.output_compression](#ini.zlib.output-compression) directive
