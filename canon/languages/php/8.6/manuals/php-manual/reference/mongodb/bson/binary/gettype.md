<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/binary/gettype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Binary::getType

Returns the Binary's type

# Description

    int MongoDB\BSON\Binary::getType()

# Parameters

# Return Values

Returns the Binary's type.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Binary::getType` example

</div>

```
<?php

$binary = new MongoDB\BSON\Binary('foo', MongoDB\BSON\Binary::TYPE_GENERIC);
var_dump($binary->getType());

?>

   
```

    int(0)

       

</div>

# See Also

BSON Types
