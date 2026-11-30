<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/stristr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stristr

Case-insensitive

strstr

# Description

    string stristr(string $haystack, string $needle, [bool $before_needle = false])

Returns all of `haystack` starting from and including the first occurrence of `needle` to the end.

# Parameters

`haystack`  
The string to search in

`needle`  
The string to search for.

`before_needle`  
If `true`, `stristr` returns the part of the `haystack` before the first occurrence of the `needle` (excluding needle).

`needle` and `haystack` are examined in a case-insensitive manner.

# Return Values

Returns the matched substring. If `needle` is not found, returns `false`.

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.0.0   | Passing an `int` as `needle` is no longer supported. |
| 7.3.0   | Passing an `int` as `needle` has been deprecated.    |

# Examples

<div class="example">

<div class="title">

`stristr` example

</div>

```
<?php
  $email = 'USER@EXAMPLE.com';
  echo stristr($email, 'e'), PHP_EOL; // outputs ER@EXAMPLE.com
  echo stristr($email, 'e', true), PHP_EOL; // outputs US
?>

    
```

</div>

<div class="example">

<div class="title">

Testing if a string is found or not

</div>

```
<?php
  $string = 'Hello World!';
  if (stristr($string, 'earth') === FALSE) {
    echo '"earth" not found in string';
  }
// outputs: "earth" not found in string
?>

    
```

</div>

# Notes

# See Also

`strstr`, `strrchr`, `stripos`, `strpbrk`, `preg_match`
