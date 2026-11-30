<!-- Source: PHP Documentation, php/doc-en, reference/bzip2/functions/bzcompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bzcompress

Compress a string into bzip2 encoded data

# Description

    string bzcompress(string $data, [int $block_size = 4], [int $work_factor = 0])

`bzcompress` compresses the given string and returns it as bzip2 encoded data.

# Parameters

`data`  
The string to compress.

`block_size`  
Specifies the blocksize used during compression and should be a number from 1 to 9 with 9 giving the best compression, but using more resources to do so.

`work_factor`  
Controls how the compression phase behaves when presented with worst case, highly repetitive, input data. The value can be between 0 and 250 with 0 being a special case.

Regardless of the `work_factor`, the generated output is the same.

# Return Values

The compressed string, or an error number if an error occurred.

# Errors/Exceptions

As of PHP 8.5.0, a ValueError is thrown if `block_size` is not between 1 and 9, or if `work_factor` is not between 0 and 250.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | A ValueError is now thrown if `block_size` is not between 1 and 9, or if `work_factor` is not between 0 and 250. |

# Examples

<div class="example">

<div class="title">

Compressing data

</div>

```
<?php
$str = "sample data";
$bzstr = bzcompress($str, 9);
echo $bzstr;
?>

   
```

</div>

# See Also

bzdecompress

bzopen

gzcompress
