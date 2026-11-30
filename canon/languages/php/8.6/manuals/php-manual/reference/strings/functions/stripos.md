<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/stripos.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stripos

Find the position of the first occurrence of a case-insensitive substring in a string

# Description

    int stripos(string $haystack, string $needle, [int $offset = 0])

Find the numeric position of the first occurrence of `needle` in the `haystack` string.

Unlike `strpos`, `stripos` is case-insensitive.

# Parameters

`haystack`  
The string to search in.

`needle`  
The string to search for.

`offset`  
If specified, search will start this number of characters counted from the beginning of the string. If the offset is negative, the search will start this number of characters counted from the end of the string.

# Return Values

Returns the position of where the needle exists relative to the beginning of the `haystack` string (independent of offset). Also note that string positions start at 0, and not 1.

Returns `false` if the needle was not found.

# Errors/Exceptions

- If `offset` is greater than the length of `haystack`, a `ValueError` will be thrown.

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.0.0   | Passing an `int` as `needle` is no longer supported. |
| 7.3.0   | Passing an `int` as `needle` has been deprecated.    |
| 7.1.0   | Support for negative `offset`s has been added.       |

# Examples

<div class="example">

<div class="title">

`stripos` examples

</div>

```
<?php
$findme    = 'a';
$mystring1 = 'xyz';
$mystring2 = 'ABC';

$pos1 = stripos($mystring1, $findme);
$pos2 = stripos($mystring2, $findme);

// Nope, 'a' is certainly not in 'xyz'
if ($pos1 === false) {
    echo "The string '$findme' was not found in the string '$mystring1'", PHP_EOL;
}

// Note our use of !==.  Simply != would not work as expected
// because the position of 'a' is the 0th (first) character.
if ($pos2 !== false) {
    echo "We found '$findme' in '$mystring2' at position $pos2", PHP_EOL;
}
?>

    
```

</div>

# Notes

# See Also

`mb_stripos`, `str_contains`, `str_ends_with`, `str_starts_with`, `strpos`, `strrpos`, `strripos`, `stristr`, `substr`, `str_ireplace`
