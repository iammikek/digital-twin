<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/str-increment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

str_increment

Increment an alphanumeric string

# Description

    string str_increment(string $string)

Returns the incremented alphanumeric ASCII `string`.

# Parameters

`string`  
The input string.

# Return Values

Returns the incremented alphanumeric ASCII string.

# Errors/Exceptions

A `ValueError` is thrown if `string` is empty.

A `ValueError` is thrown if `string` is not an alphanumeric ASCII string.

# Examples

<div class="example">

<div class="title">

Basic `str_increment` example

</div>

```
<?php
$str = 'ABC';
var_dump(str_increment($str));
?>

    
```

    string(3) "ABD"

        

</div>

<div class="example">

<div class="title">

`str_increment` example with a carry

</div>

```
<?php
$str = 'DZ';
var_dump(str_increment($str));

$str = 'ZZ';
var_dump(str_increment($str));
?>

    
```

    string(2) "EA"
    string(3) "AAA"

        

</div>

# See Also

`str_decrement`
