<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readconcern/isdefault.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadConcern::isDefault

Checks if this is the default read concern

# Description

    bool MongoDB\Driver\ReadConcern::isDefault()

Returns whether this is the default read concern (i.e. no options are specified). This method is primarily intended to be used in conjunction with MongoDB\Driver\Manager::getReadConcern to determine whether the Manager has been constructed without any read concern options.

The driver will not include a default read concern in its read operations (e.g. MongoDB\Driver\Manager::executeQuery) in order to allow the server to apply its own default. Libraries that access the Manager's read concern to include it in their own read commands should use this method to ensure that default read concerns are left unset.

# Parameters

# Return Values

Returns `true` if this is the default read concern and `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadConcern::isDefault` example

</div>

```
<?php

$rc = new MongoDB\Driver\ReadConcern(null);
var_dump($rc->isDefault());

$rc = new MongoDB\Driver\ReadConcern(MongoDB\Driver\ReadConcern::MAJORITY);
var_dump($rc->isDefault());

$manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1/?readConcernLevel=majority');
$rc = $manager->getReadConcern();
var_dump($rc->isDefault());

$manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1/');
$rc = $manager->getReadConcern();
var_dump($rc->isDefault());

?>

   
```

    bool(true)
    bool(false)
    bool(false)
    bool(true)

       

</div>

# See Also

MongoDB\Driver\Manager::getReadConcern

Read Concern reference
