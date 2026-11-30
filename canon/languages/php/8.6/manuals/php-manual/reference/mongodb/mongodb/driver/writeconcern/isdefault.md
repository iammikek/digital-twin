<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcern/isdefault.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcern::isDefault

Checks if this is the default write concern

# Description

    bool MongoDB\Driver\WriteConcern::isDefault()

Returns whether this is the default write concern (i.e. no options are specified). This method is primarily intended to be used in conjunction with MongoDB\Driver\Manager::getWriteConcern to determine whether the Manager has been constructed without any write concern options.

The driver will not include a default write concern in its write operations (e.g. MongoDB\Driver\Manager::executeBulkWrite) in order to allow the server to apply its own default, which may have been [modified](https://www.mongodb.com/docs/manual/core/replica-set-write-concern/#modify-default-write-concern). Libraries that access the Manager's write concern to include it in their own write commands should use this method to ensure that default write concerns are left unset.

# Parameters

# Return Values

Returns `true` if this is the default write concern and `false` otherwise.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcern::isDefault` example

</div>

```
<?php

$wc = new MongoDB\Driver\WriteConcern(1);
var_dump($wc->isDefault());

$manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1/?w=majority');
$wc = $manager->getWriteConcern();
var_dump($wc->isDefault());

$manager = new MongoDB\Driver\Manager('mongodb://127.0.0.1/');
$wc = $manager->getWriteConcern();
var_dump($wc->isDefault());

?>

   
```

    bool(false)
    bool(false)
    bool(true)

       

</div>

# See Also

MongoDB\Driver\Manager::getWriteConcern

Modify Default Write Concern

in the MongoDB manual

Write Concern reference
