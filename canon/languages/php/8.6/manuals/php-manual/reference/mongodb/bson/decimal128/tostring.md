<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/decimal128/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Decimal128::\_\_toString

Returns the string representation of this Decimal128

# Description

    string MongoDB\BSON\Decimal128::__toString()

# Parameters

# Return Values

Returns the string representation of this Decimal128.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Decimal128::__toString` example

</div>

```
<?php

var_dump((string) new MongoDB\BSON\Decimal128(1234.5678));
var_dump((string) new MongoDB\BSON\Decimal128(NAN));
var_dump((string) new MongoDB\BSON\Decimal128(INF));

?>

   
```

    string(9) "1234.5678"
    string(3) "NaN"
    string(8) "Infinity"

       

</div>

# See Also

Decimal128 floating-point format

BSON Types
