<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gztell.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gztell

Tell gz-file pointer read/write position

# Description

    int gztell(resource $stream)

Gets the position of the given file pointer; i.e., its offset into the uncompressed file stream.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

# Return Values

The position of the file pointer or `false` if an error occurs.

# See Also

`gzopen`, `gzseek`, `gzrewind`
