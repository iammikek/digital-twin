<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/getwriteconcern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::getWriteConcern

Return the WriteConcern for the Manager

# Description

    MongoDB\Driver\WriteConcern MongoDB\Driver\Manager::getWriteConcern()

Returns the `MongoDB\Driver\WriteConcern` for the Manager, which is derived from its URI options. This is the default write concern for writes and commands executed on the Manager.

# Parameters

# Return Values

The `MongoDB\Driver\WriteConcern` for the Manager.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Manager::getWriteConcern` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
var_dump($manager->getWriteConcern());

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017/?w=majority&wtimeoutMS=2000');
var_dump($manager->getWriteConcern());

?>

   
```

    object(MongoDB\Driver\WriteConcern)#2 (0) {
    }
    object(MongoDB\Driver\WriteConcern)#1 (2) {
      ["w"]=>
      string(8) "majority"
      ["wtimeout"]=>
      int(2000)
    }

       

</div>

# See Also

MongoDB\Driver\WriteConcern

MongoDB\Driver\Manager::\_\_construct
