<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzrewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzrewind

Rewind the position of a gz-file pointer

# Description

    bool gzrewind(resource $stream)

Sets the file position indicator of the given gz-file pointer to the beginning of the file stream.

# Parameters

`stream`  
The gz-file pointer. It must be valid, and must point to a file successfully opened by `gzopen`.

# Return Values

# See Also

`gzseek`, `gztell`
