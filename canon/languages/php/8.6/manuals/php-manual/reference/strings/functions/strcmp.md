<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strcmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strcmp

Binary safe string comparison

# Description

    int strcmp(string $string1, string $string2)

Note that this comparison is case sensitive. For case-insensitive comparison, see `strcasecmp`.

Note that this comparison is not locale aware. For locale aware comparison see `strcoll` or Collator::compare

# Parameters

`string1`  
The first string.

`string2`  
The second string.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`strcmp` example

</div>

```
<?php
$var1 = "Hello";
$var2 = "hello";
if (strcmp($var1, $var2) !== 0) {
    echo '$var1 is not equal to $var2 in a case sensitive string comparison';
}
?>

    
```

</div>

# See Also

- Full string comparison

  strcasecmp
  Collator::compare
  strcoll

- Partial string comparison

  substr_compare
  strncmp
  strstr

- Similar / other string comparison

  preg_match
  levenshtein
  metaphone
  similar_text
  soundex
