<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readpreference/getmode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadPreference::getMode

Returns the ReadPreference's "mode" option

> [!WARNING]
> This function has been *DEPRECATED* as of extension version 1.20.0 and was removed in 2.0. Applications should use MongoDB\Driver\ReadPreference::getModeString instead.

# Description

    int MongoDB\Driver\ReadPreference::getMode()

# Parameters

# Return Values

Returns the ReadPreference's "mode" option.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadPreference::getMode` example

</div>

```
<?php

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::PRIMARY);
var_dump($rp->getMode());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::PRIMARY_PREFERRED);
var_dump($rp->getMode());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY);
var_dump($rp->getMode());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY_PREFERRED);
var_dump($rp->getMode());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::NEAREST);
var_dump($rp->getMode());

?>

   
```

    int(1)
    int(5)
    int(2)
    int(6)
    int(10)

       

</div>

# See Also

MongoDB\Driver\ReadPreference::getModeString

Read Preference reference
