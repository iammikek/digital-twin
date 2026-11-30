<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcern/getjournal.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcern::getJournal

Returns the WriteConcern's "journal" option

# Description

    bool MongoDB\Driver\WriteConcern::getJournal()

# Parameters

# Return Values

Returns the WriteConcern's "journal" option.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcern::getJournal` example

</div>

```
<?php

$wc = new MongoDB\Driver\WriteConcern(1);
var_dump($wc->getJournal());

$wc = new MongoDB\Driver\WriteConcern(1, 0, true);
var_dump($wc->getJournal());

$wc = new MongoDB\Driver\WriteConcern(1, 0, false);
var_dump($wc->getJournal());

?>

   
```

    NULL
    bool(true)
    bool(false)

       

</div>

# See Also

Write Concern reference
