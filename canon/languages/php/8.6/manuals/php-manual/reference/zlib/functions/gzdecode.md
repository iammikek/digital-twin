<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzdecode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzdecode

Decodes a gzip compressed string

# Description

    string gzdecode(string $data, [int $max_length = 0])

This function returns a decoded version of the input `data`.

# Parameters

`data`  
The data to decode, encoded by `gzencode`.

`max_length`  
The maximum length of data to decode.

# Return Values

The decoded string, or .

# Errors/Exceptions

In case of failure, an `E_WARNING` level error is issued.

# See Also

`gzencode`
