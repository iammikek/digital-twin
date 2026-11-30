<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-contains.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_contains

Determine if a string contains a given substring

# Description

    bool str_contains(string $haystack, string $needle)

Performs a case-sensitive check indicating if `needle` is contained in `haystack`.

# Parameters

`haystack`  
The string to search in.

`needle`  
The substring to search for in the `haystack`.

# Return Values

Returns `true` if `needle` is in `haystack`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Using the empty string `''`

</div>

```
<?php
if (str_contains('abc', '')) {
    echo "Checking the existence of the empty string will always return true";
}
?>

    
```

```
Checking the existence of the empty string will always return true

    
```

</div>

<div class="example">

<div class="title">

Showing case-sensitivity

</div>

```
<?php
$string = 'The lazy fox jumped over the fence';

if (str_contains($string, 'lazy')) {
    echo "The string 'lazy' was found in the string\n";
}

if (str_contains($string, 'Lazy')) {
    echo 'The string "Lazy" was found in the string';
} else {
    echo '"Lazy" was not found because the case does not match';
}

?>

    
```

```
The string 'lazy' was found in the string
"Lazy" was not found because the case does not match

    
```

</div>

# Notes

# See Also

`str_ends_with`, `str_starts_with`, `stripos`, `strrpos`, `strripos`, `strstr`, `strpbrk`, `substr`, `preg_match`
