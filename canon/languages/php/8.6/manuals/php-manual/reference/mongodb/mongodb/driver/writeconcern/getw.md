<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcern/getw.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcern::getW

Returns the WriteConcern's "w" option

# Description

    string MongoDB\Driver\WriteConcern::getW()

# Parameters

# Return Values

Returns the WriteConcern's "w" option.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcern::getW` example

</div>

```
<?php

$wc = new MongoDB\Driver\WriteConcern(1);
var_dump($wc->getW());

$wc = new MongoDB\Driver\WriteConcern(MongoDB\Driver\WriteConcern::MAJORITY);
var_dump($wc->getW());

?>

   
```

    int(1)
    string(8) "majority"

       

</div>

# See Also

Write Concern reference
