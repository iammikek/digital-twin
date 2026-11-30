<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/getreadpreference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::getReadPreference

Return the ReadPreference for the Manager

# Description

    MongoDB\Driver\ReadPreference MongoDB\Driver\Manager::getReadPreference()

Returns the `MongoDB\Driver\ReadPreference` for the Manager, which is derived from its URI options. This is the default read preference for queries and commands executed on the Manager.

# Parameters

# Return Values

The `MongoDB\Driver\ReadPreference` for the Manager.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Manager::getReadPreference` example

</div>

```
<?php

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
var_dump($manager->getReadPreference());

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017/?readPreference=secondaryPreferred&readPreferenceTags=dc:ny,rack:1&readPreferenceTags=dc:ny&readPreferenceTags=');
var_dump($manager->getReadPreference());

?>

   
```

    object(MongoDB\Driver\ReadPreference)#2 (1) {
      ["mode"]=>
      string(7) "primary"
    }
    object(MongoDB\Driver\ReadPreference)#1 (2) {
      ["mode"]=>
      string(18) "secondaryPreferred"
      ["tags"]=>
      array(3) {
        [0]=>
        object(stdClass)#3 (2) {
          ["dc"]=>
          string(2) "ny"
          ["rack"]=>
          string(1) "1"
        }
        [1]=>
        object(stdClass)#4 (1) {
          ["dc"]=>
          string(2) "ny"
        }
        [2]=>
        object(stdClass)#5 (0) {
        }
      }
    }

       

</div>

# See Also

MongoDB\Driver\ReadPreference

MongoDB\Driver\Manager::\_\_construct
