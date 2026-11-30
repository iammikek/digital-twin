<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-substr-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_substr_count

Count the number of substring occurrences

# Description

    int mb_substr_count(string $haystack, string $needle, [string $encoding = null])

Counts the number of times the `needle` substring occurs in the `haystack` `string`.

# Parameters

`haystack`  
The `string` being checked.

`needle`  
The `string` being found.

`encoding`  

# Return Values

The number of times the `needle` substring occurs in the `haystack` `string`.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`mb_substr_count` example

</div>

```
<?php
echo mb_substr_count("This is a test", "is"); // prints out 2
?>

    
```

</div>

# See Also

`mb_strpos`, `mb_substr`, `substr_count`
