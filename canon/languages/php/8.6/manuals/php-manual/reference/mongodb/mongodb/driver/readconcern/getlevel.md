<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readconcern/getlevel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadConcern::getLevel

Returns the ReadConcern's "level" option

# Description

    string MongoDB\Driver\ReadConcern::getLevel()

# Parameters

# Return Values

Returns the ReadConcern's "level" option.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadConcern::getLevel` example

</div>

```
<?php

$rc = new MongoDB\Driver\ReadConcern();
var_dump($rc->getLevel());

$rc = new MongoDB\Driver\ReadConcern(MongoDB\Driver\ReadConcern::LOCAL);
var_dump($rc->getLevel());

$rc = new MongoDB\Driver\ReadConcern(MongoDB\Driver\ReadConcern::MAJORITY);
var_dump($rc->getLevel());

?>

   
```

    NULL
    string(5) "local"
    string(8) "majority"

       

</div>

# See Also

Read Concern reference
