<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/bulkwrite/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\BulkWrite::count

Count number of write operations in the bulk

# Description

    int MongoDB\Driver\BulkWrite::count()

Returns the number of write operations added to the `MongoDB\Driver\BulkWrite` object.

# Parameters

# Return Values

Returns number of write operations added to the `MongoDB\Driver\BulkWrite` object.

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.2.0 | Returns the number of write operations added to the `MongoDB\Driver\BulkWrite` object. Earlier versions returned the expected number of client-to-server roundtrips required to execute all write operations. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\BulkWrite::count` example

</div>

```
<?php

$bulk = new MongoDB\Driver\BulkWrite;
$bulk->insert(['_id' => 1, 'x' => 1]);
$bulk->insert(['_id' => 2, 'x' => 2]);
$bulk->update(['x' => 2], ['$set' => ['x' => 1]]);
$bulk->delete(['x' => 1]);

var_dump(count($bulk));

?>

   
```

    int(4)

       

</div>
