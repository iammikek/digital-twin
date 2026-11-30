<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionremove/execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionRemove::execute

Execute remove operation

# Description

    mysql_xdevapi\Result mysql_xdevapi\CollectionRemove::execute()

The execute function needs to be invoked in order to trigger the client to send the CRUD operation request to the server.

# Parameters

# Return Values

Result object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionRemove::execute` example

</div>

```
<?php

$res = $coll->remove('true')->sort('age desc')->limit(2)->execute();

?>

   
```

</div>
