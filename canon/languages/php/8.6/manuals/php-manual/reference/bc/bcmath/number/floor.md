<!-- Source: PHP Documentation, php/doc-en, reference/bc/bcmath/number/floor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

BcMath\Number::floor

Rounds down an arbitrary precision number

# Description

    BcMath\Number BcMath\Number::floor()

Returns the next highest integer value by rounding down `$this` if necessary.

# Parameters

# Examples

<div class="example">

<div class="title">

BcMath\Number::floor example

</div>

```
<?php
$num1 = new BcMath\Number('4.3')->floor();
$num2 = new BcMath\Number('9.999')->floor();
$num3 = new BcMath\Number('-3.14')->floor();

var_dump($num1, $num2, $num3);
?>

   
```

    object(BcMath\Number)#2 (2) {
      ["value"]=>
      string(1) "4"
      ["scale"]=>
      int(0)
    }
    object(BcMath\Number)#3 (2) {
      ["value"]=>
      string(1) "9"
      ["scale"]=>
      int(0)
    }
    object(BcMath\Number)#4 (2) {
      ["value"]=>
      string(2) "-4"
      ["scale"]=>
      int(0)
    }

       

</div>

# See Also

bcfloor

BcMath\Number::ceil

BcMath\Number::round
