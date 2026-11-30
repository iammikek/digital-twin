<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/decimal128/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Decimal128::\_\_construct

Construct a new Decimal128

# Description

    MongoDB\BSON\Decimal128::__construct(string $value)

# Parameters

`value` (`string`)  
A decimal string.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if

value

is not a valid decimal string.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Decimal128::__construct` example

</div>

```
<?php

var_dump(new MongoDB\BSON\Decimal128(1234.5678));
var_dump(new MongoDB\BSON\Decimal128(NAN));
var_dump(new MongoDB\BSON\Decimal128(INF));

?>

   
```

    object(MongoDB\BSON\Decimal128)#1 (1) {
      ["dec"]=>
      string(9) "1234.5678"
    }
    object(MongoDB\BSON\Decimal128)#1 (1) {
      ["dec"]=>
      string(3) "NaN"
    }
    object(MongoDB\BSON\Decimal128)#1 (1) {
      ["dec"]=>
      string(8) "Infinity"
    }


       

</div>

# See Also

Decimal128 floating-point format

BSON Types
