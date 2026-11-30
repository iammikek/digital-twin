<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strripos.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strripos

Find the position of the last occurrence of a case-insensitive substring in a string

# Description

    int strripos(string $haystack, string $needle, [int $offset = 0])

Find the numeric position of the last occurrence of `needle` in the `haystack` string.

Unlike `strrpos`, `strripos` is case-insensitive.

# Parameters

`haystack`  
The string to search in.

`needle`  
The string to search for.

`offset`  
If zero or positive, the search is performed left to right skipping the first `offset` bytes of the `haystack`.

If negative, the search is performed right to left skipping the last `offset` bytes of the `haystack` and searching for the first occurrence of `needle`.

> [!NOTE]
> This is effectively looking for the last occurrence of `needle` before the last `offset` bytes.

# Return Values

Returns the position where the `needle` exists relative to the beginning of the `haystack` string (independent of search direction or `offset`).

> [!NOTE]
> String positions start at 0, and not 1.

Returns `false` if the `needle` was not found.

# Errors/Exceptions

- If `offset` is greater than the length of `haystack`, a `ValueError` will be thrown.

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.0.0   | Passing an `int` as `needle` is no longer supported. |
| 7.3.0   | Passing an `int` as `needle` has been deprecated.    |

# Examples

<div class="example">

<div class="title">

A simple `strripos` example

</div>

```
<?php

$haystack = 'ababcd';
$needle   = 'aB';

$pos      = strripos($haystack, $needle);

if ($pos === false) {
    echo "Sorry, we did not find `$needle` in `$haystack`";
} else {
    echo "Congratulations!\n";
    echo "We found the last `$needle` in `$haystack` at position `$pos`";
}

?>

    
```

    Congratulations!
    We found the last `aB` in `ababcd` at position `2`

        

</div>

# See Also

`strpos`, `stripos`, `strrpos`, `strrchr`, `stristr`, `substr`
