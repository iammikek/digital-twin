<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/getreadconcern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::getReadConcern

Return the ReadConcern for the Manager

# Description

    MongoDB\Driver\ReadConcern MongoDB\Driver\Manager::getReadConcern()

Returns the `MongoDB\Driver\ReadConcern` for the Manager, which is derived from its URI options. This is the default read concern for queries and commands executed on the Manager.

# Parameters

# Return Values

The `MongoDB\Driver\ReadConcern` for the Manager.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Manager::getReadConcern` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
var_dump($manager->getReadConcern());

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017/?readConcernLevel=local');
var_dump($manager->getReadConcern());

?>

   
```

    object(MongoDB\Driver\ReadConcern)#2 (0) {
    }
    object(MongoDB\Driver\ReadConcern)#1 (1) {
      ["level"]=>
      string(5) "local"
    }

       

</div>

# See Also

MongoDB\Driver\ReadConcern

MongoDB\Driver\Manager::\_\_construct
