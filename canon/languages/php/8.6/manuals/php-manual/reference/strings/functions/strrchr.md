<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strrchr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strrchr

Find the last occurrence of a character in a string

# Description

    string strrchr(string $haystack, string $needle, [bool $before_needle = false])

This function returns the portion of `haystack` which starts at the last occurrence of `needle` and goes until the end of `haystack`.

# Parameters

`haystack`  
The string to search in

`needle`  
If `needle` contains more than one character, only the first is used. This behavior is different from that of `strstr`.

`before_needle`  
If `true`, `strrchr` returns the part of the `haystack` before the last occurrence of the `needle` (excluding the needle).

# Return Values

This function returns the portion of string, or `false` if `needle` is not found.

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.3.0   | The `before_needle` parameter was added.             |
| 8.0.0   | Passing an `int` as `needle` is no longer supported. |
| 7.3.0   | Passing an `int` as `needle` has been deprecated.    |

# Examples

<div class="example">

<div class="title">

`strrchr` example

</div>

```
<?php
$ext = strrchr('somefile.txt', '.');
echo "file extension: $ext \n";
$ext = $ext ? strtolower(substr($ext, 1)) : '';
echo "file extension: $ext";
?>

    
```

    file extension: .txt
    file extension: txt

        

</div>

# Notes

# See Also

`strstr`, `strrpos`
