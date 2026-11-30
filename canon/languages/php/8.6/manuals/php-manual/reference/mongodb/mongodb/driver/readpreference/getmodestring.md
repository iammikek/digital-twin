<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readpreference/getmodestring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadPreference::getModeString

Returns the ReadPreference's "mode" option

# Description

    string MongoDB\Driver\ReadPreference::getModeString()

# Parameters

# Return Values

Returns the ReadPreference's "mode" option as a string.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadPreference::getModeString` example

</div>

```
<?php

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::PRIMARY);
var_dump($rp->getModeString());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::PRIMARY_PREFERRED);
var_dump($rp->getModeString());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY);
var_dump($rp->getModeString());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY_PREFERRED);
var_dump($rp->getModeString());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::NEAREST);
var_dump($rp->getModeString());

?>

   
```

    string(7) "primary"
    string(16) "primaryPreferred"
    string(9) "secondary"
    string(18) "secondaryPreferred"
    string(7) "nearest"

       

</div>

# See Also

MongoDB\Driver\ReadPreference::getMode

Read Preference reference
