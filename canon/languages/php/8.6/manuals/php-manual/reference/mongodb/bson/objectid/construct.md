<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/objectid/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\ObjectId::\_\_construct

Construct a new ObjectId

# Description

    MongoDB\BSON\ObjectId::__construct([string $id = null])

# Parameters

`id` (`string`)  
A 24-character hexadecimal string. If not provided, the extension will generate an ObjectId.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if

id

is not a 24-character hexadecimal string.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\ObjectId::__construct` example

</div>

```
<?php

var_dump(new MongoDB\BSON\ObjectId());

var_dump(new MongoDB\BSON\ObjectId('000000000000000000000001'));

?>

   
```

    object(MongoDB\BSON\ObjectId)#1 (1) {
      ["oid"]=>
      string(24) "56732d3dda14d81214634921"
    }
    object(MongoDB\BSON\ObjectId)#1 (1) {
      ["oid"]=>
      string(24) "000000000000000000000001"
    }


       

</div>

# See Also

ObjectId Reference

BSON Types: ObjectId
