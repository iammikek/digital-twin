<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readconcern/bsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadConcern::bsonSerialize

Returns an object for BSON serialization

# Description

    stdClass MongoDB\Driver\ReadConcern::bsonSerialize()

# Parameters

# Return Values

Returns an object for serializing the ReadConcern as BSON.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadConcern::bsonSerialize` with empty read concern

</div>

```
<?php

$rc = new MongoDB\Driver\ReadConcern;
var_dump($rc->bsonSerialize());

echo "\n", MongoDB\BSON\Document::fromPHP($rc)->toRelaxedExtendedJSON();

?>

   
```

    object(stdClass)#2 (0) {
    }

    { }

       

</div>

<div class="example">

<div class="title">

`MongoDB\Driver\ReadConcern::bsonSerialize` with local read concern

</div>

```
<?php

$rc = new MongoDB\Driver\ReadConcern(MongoDB\Driver\ReadConcern::LOCAL);
var_dump($rc->bsonSerialize());

echo "\n", MongoDB\BSON\Document::fromPHP($rc)->toRelaxedExtendedJSON();

?>

   
```

    object(stdClass)#2 (1) {
      ["level"]=>
      string(5) "local"
    }

    { "level" : "local" }

       

</div>

# See Also

MongoDB\BSON\Serializable::bsonSerialize

Read Concern reference
