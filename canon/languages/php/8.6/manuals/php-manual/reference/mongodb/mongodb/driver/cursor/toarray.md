<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursor/toarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Cursor::toArray

Returns an array containing all results for this cursor

# Description

    array MongoDB\Driver\Cursor::toArray()

Iterates the cursor and returns its results in an array. `MongoDB\Driver\Cursor::setTypeMap` may be used to control how documents are unserialized into PHP values.

# Parameters

# Return Values

Returns an `array` containing all results for this cursor.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Cursor::toArray` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager("mongodb://localhost:27017");

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['x' => 1]);
$bulk->insert(['x' => 2]);
$bulk->insert(['x' => 3]);
$manager->executeBulkWrite('db.collection', $bulk);

$query = new MongoDB\Driver\Query([]);
$cursor = $manager->executeQuery('db.collection', $query);

var_dump($cursor->toArray());

?>

   
```

    array(3) {
      [0]=>
      object(stdClass)#6 (2) {
        ["_id"]=>
        object(MongoDB\BSON\ObjectId)#5 (1) {
          ["oid"]=>
          string(24) "564259a96118fd40b41bcf61"
        }
        ["x"]=>
        int(1)
      }
      [1]=>
      object(stdClass)#8 (2) {
        ["_id"]=>
        object(MongoDB\BSON\ObjectId)#7 (1) {
          ["oid"]=>
          string(24) "564259a96118fd40b41bcf62"
        }
        ["x"]=>
        int(2)
      }
      [2]=>
      object(stdClass)#10 (2) {
        ["_id"]=>
        object(MongoDB\BSON\ObjectId)#9 (1) {
          ["oid"]=>
          string(24) "564259a96118fd40b41bcf63"
        }
        ["x"]=>
        int(3)
      }
    }

       

</div>

# See Also

MongoDB\Driver\Cursor::setTypeMap
