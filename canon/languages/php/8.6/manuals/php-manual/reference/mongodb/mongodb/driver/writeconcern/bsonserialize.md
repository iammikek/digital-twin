<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcern/bsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcern::bsonSerialize

Returns an object for BSON serialization

# Description

    stdClass MongoDB\Driver\WriteConcern::bsonSerialize()

# Parameters

# Return Values

Returns an object for serializing the WriteConcern as BSON.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcern::bsonSerialize` with majority write concern

</div>

```
<?php

$wc = new MongoDB\Driver\WriteConcern(MongoDB\Driver\WriteConcern::MAJORITY);
var_dump($wc->bsonSerialize());

echo "\n", MongoDB\BSON\Document::fromPHP($wc)->toRelaxedExtendedJSON();

?>

   
```

    object(stdClass)#2 (1) {
      ["w"]=>
      string(8) "majority"
    }

    { "w" : "majority" }

       

</div>

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcern::bsonSerialize` with wtimeout and journal

</div>

```
<?php

$wc = new MongoDB\Driver\WriteConcern(2, 1000, true);
var_dump($wc->bsonSerialize());

echo "\n", MongoDB\BSON\Document::fromPHP($wc)->toRelaxedExtendedJSON();

?>

   
```

    object(stdClass)#2 (3) {
      ["w"]=>
      int(2)
      ["j"]=>
      bool(true)
      ["wtimeout"]=>
      int(1000)
    }

    { "w" : 2, "j" : true, "wtimeout" : 1000 }

       

</div>

# See Also

MongoDB\BSON\Serializable::bsonSerialize

Write Concern reference
