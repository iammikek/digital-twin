<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-starts-with.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_starts_with

Checks if a string starts with a given substring

# Description

    bool str_starts_with(string $haystack, string $needle)

Performs a case-sensitive check indicating if `haystack` begins with `needle`.

# Parameters

`haystack`  
The string to search in.

`needle`  
The substring to search for in the `haystack`.

# Return Values

Returns `true` if `haystack` begins with `needle`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

Using the empty string `''`

</div>

```
<?php
if (str_starts_with('abc', '')) {
    echo "All strings start with the empty string";
}
?>

    
```

```
All strings start with the empty string

    
```

</div>

<div class="example">

<div class="title">

Showing case-sensitivity

</div>

```
<?php
$string = 'The lazy fox jumped over the fence';

if (str_starts_with($string, 'The')) {
    echo "The string starts with 'The'\n";
}

if (str_starts_with($string, 'the')) {
    echo 'The string starts with "the"';
} else {
    echo '"the" was not found because the case does not match';
}

?>

    
```

```
The string starts with 'The'
"the" was not found because the case does not match

    
```

</div>

# Notes

# See Also

`str_contains`, `str_ends_with`, `stripos`, `strrpos`, `strripos`, `strstr`, `strpbrk`, `substr`, `preg_match`
