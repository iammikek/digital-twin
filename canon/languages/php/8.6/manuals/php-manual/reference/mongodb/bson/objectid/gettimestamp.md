<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/objectid/gettimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\ObjectId::getTimestamp

Returns the timestamp component of this ObjectId

# Description

    int MongoDB\BSON\ObjectId::getTimestamp()

The timestamp component of an ObjectId is its most significant 32 bits, which denotes the number of seconds since the Unix epoch. This value is read as an unsigned 32-bit integer with big-endian byte order.

# Parameters

# Return Values

Returns the timestamp component of this ObjectId.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\ObjectId::getTimestamp` example

</div>

```
<?php

var_dump((new MongoDB\BSON\ObjectId())->getTimestamp());

var_dump((new MongoDB\BSON\ObjectId('0000002a0000000000000000'))->getTimestamp());

?>

   
```

    integer(1484854719)
    integer(42)

       

</div>

# See Also

ObjectId Reference

BSON Types: ObjectId
