<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-ends-with.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_ends_with

Checks if a string ends with a given substring

# Description

    bool str_ends_with(string $haystack, string $needle)

Performs a case-sensitive check indicating if `haystack` ends with `needle`.

# Parameters

`haystack`  
The string to search in.

`needle`  
The substring to search for in the `haystack`.

# Return Values

Returns `true` if `haystack` ends with `needle`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Using the empty string `''`

</div>

```
<?php
if (str_ends_with('abc', '')) {
    echo "All strings end with the empty string";
}
?>

    
```

```
All strings end with the empty string

    
```

</div>

<div class="example">

<div class="title">

Showing case-sensitivity

</div>

```
<?php
$string = 'The lazy fox jumped over the fence';

if (str_ends_with($string, 'fence')) {
    echo "The string ends with 'fence'\n";
}

if (str_ends_with($string, 'Fence')) {
    echo 'The string ends with "Fence"';
} else {
    echo '"Fence" was not found because the case does not match';
}

?>

    
```

```
The string ends with 'fence'
"Fence" was not found because the case does not match

    
```

</div>

# Notes

# See Also

`str_contains`, `str_starts_with`, `stripos`, `strrpos`, `strripos`, `strstr`, `strpbrk`, `substr`, `preg_match`
