<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/writeconcern/getwtimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\WriteConcern::getWtimeout

Returns the WriteConcern's "wtimeout" option

# Description

    int MongoDB\Driver\WriteConcern::getWtimeout()

# Parameters

# Return Values

Returns the WriteConcern's "wtimeout" option.

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.7.0 | On 32-bit systems, this method will always truncate the `wTimeout` value if it exceeds the 32-bit range. In that case, a warning will be emitted. |

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\WriteConcern::getWtimeout` example

</div>

```
<?php

$wc = new MongoDB\Driver\WriteConcern(1);
var_dump($wc->getWtimeout());

$wc = new MongoDB\Driver\WriteConcern(MongoDB\Driver\WriteConcern::MAJORITY, 3000);
var_dump($wc->getWtimeout());

?>

   
```

    int(0)
    int(3000)

       

</div>

# See Also

Write Concern reference
