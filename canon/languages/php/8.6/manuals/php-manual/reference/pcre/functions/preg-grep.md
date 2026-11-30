<!-- Source: PHP Documentation, php/doc-en, reference/pcre/functions/preg-grep.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

preg_grep

Return array entries that match the pattern

# Description

    array preg_grep(string $pattern, array $array, [int $flags = 0])

Returns the array consisting of the elements of the `array` array that match the given `pattern`.

# Parameters

`pattern`  
The pattern to search for, as a string.

`array`  
The input array.

`flags`  
If set to `PREG_GREP_INVERT`, this function returns the elements of the input array that do *not* match the given `pattern`.

# Return Values

Returns an array indexed using the keys from the `array` array, .

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`preg_grep` example

</div>

```
<?php
$array = [ "4", M_PI, "2.74", 42 ];

// return all array elements containing floating point numbers
$fl_array = preg_grep("/^(\d+)?\.\d+$/", $array);

var_dump($fl_array);
?>

    
```

</div>

# See Also

[PCRE Patterns](#pcre.pattern), `preg_quote`, `preg_match_all`, `preg_filter`, `preg_last_error`
