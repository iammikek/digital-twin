<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcfloor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcfloor

Round down arbitrary precision number

# Description

    string bcfloor(string $num)

Returns the next lowest integer value by rounding down `num` if necessary.

# 

# Return Values

Returns a numeric string representing `num` rounded down to the nearest integer.

# Examples

<div class="example">

<div class="title">

`bcfloor` example

</div>

```
<?php
var_dump(bcfloor('4.3'));
var_dump(bcfloor('9.999'));
var_dump(bcfloor('-3.14'));
?>

   
```

```
string(1) "4"
string(1) "9"
string(2) "-4"

   
```

</div>

# See Also

bcceil

bcround

BcMath\Number::floor
