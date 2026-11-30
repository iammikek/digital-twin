<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/readgzfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readgzfile

Output a gz-file

# Description

    int readgzfile(string $filename, [bool $use_include_path = false])

Reads a file, decompresses it and writes it to standard output.

`readgzfile` can be used to read a file which is not in gzip format; in this case `readgzfile` will directly read from the file without decompression.

# Parameters

`filename`  
The file name. This file will be opened from the filesystem and its contents written to standard output.

`use_include_path`  
When set to `true` the [include_path](#ini.include-path) will be used to determine which file to open.

# Return Values

Returns the number of (uncompressed) bytes read from the file on success,

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `use_include_path` is now of type `bool`. Previously, it was of type `int`. |
| 8.5.0 | The default stream context (see `stream_context_set_default`) is now used when opening the file. Previously, it was ignored. |

# See Also

`gzpassthru`, `gzfile`, `gzopen`
