<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcceil.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcceil

Round up arbitrary precision number

# Description

    string bcceil(string $num)

Returns the next highest integer value by rounding up `num` if necessary.

# Parameters

`num`  
The value to round.

# Return Values

Returns a numeric string representing `num` rounded up to the nearest integer.

# Errors/Exceptions

This function throws a ValueError if `num` is not a well-formed BCMath numeric string.

# Examples

<div class="example">

<div class="title">

`bcceil` example

</div>

```
<?php
var_dump(bcceil('4.3'));
var_dump(bcceil('9.999'));
var_dump(bcceil('-3.14'));
?>

   
```

```
string(1) "5"
string(2) "10"
string(2) "-3"

   
```

</div>

# See Also

bcfloor

bcround

BcMath\Number::ceil
