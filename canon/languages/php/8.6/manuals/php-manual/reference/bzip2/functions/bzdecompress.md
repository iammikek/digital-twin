<!-- Source: PHP Documentation, php/doc-en, reference/bzip2/functions/bzdecompress.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bzdecompress

Decompresses bzip2 encoded data

# Description

    string bzdecompress(string $data, [bool $use_less_memory = false])

`bzdecompress` decompresses the given string containing bzip2 encoded data.

# Parameters

`data`  
The string to decompress.

`use_less_memory`  
If `true`, an alternative decompression algorithm will be used which uses less memory (the maximum memory requirement drops to around 2300K) but works at roughly half the speed.

See the [bzip2 documentation](https://www.sourceware.org/bzip2/) for more information about this feature.

# Return Values

The decompressed string, or `false` or an error number if an error occurred.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The type of `use_less_memory` has been changed from `int` to `bool`. Previously, the default value was `0`. |

# Examples

<div class="example">

<div class="title">

Decompressing a String

</div>

```
<?php
$start_str = "This is not an honest face?";
$bzstr = bzcompress($start_str);

echo "Compressed String: ";
echo $bzstr;
echo "\n<br />\n";

$str = bzdecompress($bzstr);
echo "Decompressed String: ";
echo $str;
echo "\n<br />\n";
?>

   
```

</div>

# See Also

bzcompress
