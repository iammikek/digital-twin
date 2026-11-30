<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readconcern/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadConcern::\_\_construct

Create a new ReadConcern

# Description

    MongoDB\Driver\ReadConcern::__construct([string $level = null])

Constructs a new `MongoDB\Driver\ReadConcern`, which is an immutable value object.

# Parameters

`level`  
The [read concern level](https://www.mongodb.com/docs/manual/reference/read-concern/#read-concern-levels). You may use, but are not limited to, one of the [class constants](#mongodb-driver-readconcern.constants).

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadConcern::__construct` example

</div>

```
<?php

/* Unspecified read isolation level (uses the server's default behavior) */
$rc = new MongoDB\Driver\ReadConcern();

/* Request read isolation from a single replica set node */
$rc = new MongoDB\Driver\ReadConcern(MongoDB\Driver\ReadConcern::LOCAL);

/* Request read isolation from a majority of the replica set nodes */
$rc = new MongoDB\Driver\ReadConcern(MongoDB\Driver\ReadConcern::MAJORITY);

?>

   
```

</div>

# See Also

Read Concern reference
