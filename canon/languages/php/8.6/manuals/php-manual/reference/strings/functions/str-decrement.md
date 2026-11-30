<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-decrement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_decrement

Decrement an alphanumeric string

# Description

    string str_decrement(string $string)

Returns the decremented alphanumeric ASCII `string`.

# Parameters

`string`  
The input string.

# Return Values

Returns the decremented alphanumeric ASCII string.

# Errors/Exceptions

A `ValueError` is thrown if `string` is empty.

A `ValueError` is thrown if `string` is not an alphanumeric ASCII string.

A `ValueError` is thrown if `string` cannot be decremented. For example, `"A"` or `"0"`.

# Examples

<div class="example">

<div class="title">

Basic `str_decrement` example

</div>

```
<?php
$str = 'ABC';
var_dump(str_decrement($str));
?>

    
```

    string(3) "ABB"

        

</div>

<div class="example">

<div class="title">

`str_decrement` example with a carry

</div>

```
<?php
$str = 'ZA';
var_dump(str_decrement($str));

$str = 'AA';
var_dump(str_decrement($str));
?>

    
```

    string(2) "YZ"
    string(1) "Z"

        

</div>

# See Also

`str_increment`
