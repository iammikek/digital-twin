<!-- Source: PHP Documentation, php/doc-en, reference/lzf/functions/lzf-decompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

lzf_decompress

LZF decompression

# Description

    string lzf_decompress(string $data)

`lzf_compress` decompresses the given `data` string containing lzf encoded data.

# Parameters

`data`  
The compressed string.

# Return Values

Returns the decompressed data or `false` if an error occurred.

# See Also

lzf_compress
