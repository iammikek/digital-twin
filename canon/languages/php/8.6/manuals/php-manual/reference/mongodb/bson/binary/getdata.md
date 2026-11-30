<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/binary/getdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Binary::getData

Returns the Binary's data

# Description

    string MongoDB\BSON\Binary::getData()

# Parameters

# Return Values

Returns the Binary's data.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Binary::getData` example

</div>

```
<?php

$binary = new MongoDB\BSON\Binary('foo', MongoDB\BSON\Binary::TYPE_GENERIC);
var_dump($binary->getData());

?>

   
```

    string(3) "foo"

       

</div>

# See Also

BSON Types
