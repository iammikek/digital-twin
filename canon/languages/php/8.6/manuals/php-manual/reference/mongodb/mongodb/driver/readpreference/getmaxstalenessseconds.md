<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readpreference/getmaxstalenessseconds.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadPreference::getMaxStalenessSeconds

Returns the ReadPreference's "maxStalenessSeconds" option

# Description

    int MongoDB\Driver\ReadPreference::getMaxStalenessSeconds()

# Parameters

# Return Values

Returns the ReadPreference's "maxStalenessSeconds" option. If no max staleness has been specified, `MongoDB\Driver\ReadPreference::NO_MAX_STALENESS` will be returned.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadPreference::getMaxStalenessSeconds` example

</div>

```
<?php

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY);
var_dump($rp->getMaxStalenessSeconds());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY, null, [
    'maxStalenessSeconds' => MongoDB\Driver\ReadPreference::NO_MAX_STALENESS,
]);
var_dump($rp->getMaxStalenessSeconds());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY, null, [
    'maxStalenessSeconds' => MongoDB\Driver\ReadPreference::SMALLEST_MAX_STALENESS_SECONDS,
]);
var_dump($rp->getMaxStalenessSeconds());

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::SECONDARY, null, [
    'maxStalenessSeconds' => 1000,
]);
var_dump($rp->getMaxStalenessSeconds());

?>

   
```

    int(-1)
    int(-1)
    int(90)
    int(1000)

       

</div>

# See Also

Read Preference reference
