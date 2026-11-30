<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\Manager` is the main entry point to the extension. It is responsible for maintaining connections to MongoDB (be it standalone server, replica set, or sharded cluster).

</div>

<div data-wrapper="1" role="class">

No connection to MongoDB is made upon instantiating the Manager. This means the `MongoDB\Driver\Manager` can always be constructed, even though one or more MongoDB servers are down.

</div>

<div data-wrapper="1" role="class">

Any write or query can throw connection exceptions as connections are created lazily. A MongoDB server may also become unavailable during the life time of the script. It is therefore important that all actions on the Manager to be wrapped in try/catch statements.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Manager

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Manager

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Examples

<div class="example" role="class">

<div class="title">

`MongoDB\Driver\Manager::__construct` basic example

</div>

`var_dump`ing a `MongoDB\Driver\Manager` will print out various details about the manager that are otherwise not normally exposed. This can be useful to debug how the driver views your MongoDB setup, and which options are used.

```
<?php

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
var_dump($manager);

?>

    
```

    object(MongoDB\Driver\Manager)#1 (2) {
      ["uri"]=>
      string(26) "mongodb://127.0.0.1:27017/"
      ["cluster"]=>
      array(0) {
      }
    }

        

</div>
