<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strstr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strstr

Find the first occurrence of a string

# Description

    string strstr(string $haystack, string $needle, [bool $before_needle = false])

Returns part of `haystack` string starting from and including the first occurrence of `needle` to the end of `haystack`.

> [!NOTE]
> This function is case-sensitive. For case-insensitive searches, use `stristr`.

> [!NOTE]
> If it is only required to determine if a particular `needle` occurs within `haystack`, the faster and less memory intensive `str_contains` function should be used instead.

# Parameters

`haystack`  
The input string.

`needle`  
The string to search for.

`before_needle`  
If `true`, `strstr` returns the part of the `haystack` before the first occurrence of the `needle` (excluding the needle).

# Return Values

Returns the portion of string, or `false` if `needle` is not found.

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.0.0   | Passing an `int` as `needle` is no longer supported. |
| 7.3.0   | Passing an `int` as `needle` has been deprecated.    |

# Examples

<div class="example">

<div class="title">

`strstr` example

</div>

```
<?php
$email  = 'name@example.com';
$domain = strstr($email, '@');
echo $domain, PHP_EOL; // prints @example.com

$user = strstr($email, '@', true);
echo $user, PHP_EOL; // prints name
?>

    
```

</div>

# See Also

`stristr`, `strrchr`, `strpos`, `strpbrk`, `preg_match`
