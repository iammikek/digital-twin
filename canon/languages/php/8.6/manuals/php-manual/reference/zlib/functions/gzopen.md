<!-- Source: PHP Documentation, php/doc-en, reference/zlib/functions/gzopen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gzopen

Open gz-file

# Description

    resource gzopen(string $filename, string $mode, [bool $use_include_path = false])

Opens a gzip (.gz) file for reading or writing.

`gzopen` can be used to read a file which is not in gzip format; in this case `gzread` will directly read from the file without decompression.

# Parameters

`filename`  
The file name.

`mode`  
As in `fopen` (`rb` or `wb`) but can also include a compression level (`wb9`) or a strategy: `f` for filtered data as in `wb6f`, `h` for `Huffman only compression` as in `wb1h`. (See the description of `deflateInit2` in `zlib.h` for more information about the strategy parameter.)

`use_include_path`  
If set to `true`, files in the [include_path](#ini.include-path) are searched for too.

# Return Values

Returns a file pointer to the file opened, after that, everything you read from this file descriptor will be transparently decompressed and what you write gets compressed.

If the open fails, the function returns `false`.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | `use_include_path` is now of type `bool`. Previously, it was of type `int`. |
| 8.5.0 | The default stream context (see `stream_context_set_default`) is now used when opening the file. Previously, it was ignored. |
| 8.5.0 | `flock` can now be used on the returned file pointer. Previously, it always returned `false`. |

# Examples

<div class="example">

<div class="title">

`gzopen` Example

</div>

```
<?php
$fp = gzopen("/tmp/file.gz", "r");
?>

    
```

</div>

# See Also

`gzclose`
