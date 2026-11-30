<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/timestamp/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Timestamp::\_\_construct

Construct a new Timestamp

# Description

    MongoDB\BSON\Timestamp::__construct(int $increment, int $timestamp)

# Parameters

`increment` (`int`)  
32-bit integer denoting the incrementing ordinal for operations within a given second.

`timestamp` (`int`)  
32-bit integer denoting seconds since the Unix epoch.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Timestamp::__construct` example

</div>

```
<?php

$timestamp = new MongoDB\BSON\Timestamp(1234, 5678);

?>

   
```

    object(MongoDB\BSON\Timestamp)#1 (2) {
      ["increment"]=>
      int(1234)
      ["timestamp"]=>
      int(5678)
    }

       

</div>

# See Also

BSON Types: Timestamps
