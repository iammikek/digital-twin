<!-- Source: PHP Documentation, php/doc-en, reference/bc/bcmath/number/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

BcMath\Number::\_\_construct

Creates a BcMath\Number object

# Description

<div data-wrapper="1" role="BcMath\\Number">

public

</div>

<div data-wrapper="1" role="BcMath\\Number">

BcMath\Number::\_\_construct

</div>

<div data-wrapper="1" role="BcMath\\Number">

string

</div>

<div data-wrapper="1" role="BcMath\\Number">

int

</div>

<div data-wrapper="1" role="BcMath\\Number">

num

</div>

Creates a `BcMath\Number` object from an `int` or `string` value.

# Parameters

`num`  
An `int` or `string` value. If `num` is a `int`, the BcMath\Number::scale is always set to `0`. If `num` is a `string`, it must be a valid number, and the BcMath\Number::scale is automatically set by parsing the string.

# Errors/Exceptions

This method throws a ValueError if `num` is `string` and not a well-formed BCMath numeric string.

# Examples

<div class="example">

<div class="title">

BcMath\Number::\_\_construct example

</div>

```
<?php
$num1 = new BcMath\Number(100);
$num2 = new BcMath\Number('-200');
$num3 = new BcMath\Number('300.00');

var_dump($num1, $num2, $num3);
?>

   
```

    object(BcMath\Number)#1 (2) {
      ["value"]=>
      string(3) "100"
      ["scale"]=>
      int(0)
    }
    object(BcMath\Number)#2 (2) {
      ["value"]=>
      string(4) "-200"
      ["scale"]=>
      int(0)
    }
    object(BcMath\Number)#3 (2) {
      ["value"]=>
      string(6) "300.00"
      ["scale"]=>
      int(2)
    }

       

</div>

# See Also

BcMath\Number::\_\_serialize

BcMath\Number::\_\_unserialize
