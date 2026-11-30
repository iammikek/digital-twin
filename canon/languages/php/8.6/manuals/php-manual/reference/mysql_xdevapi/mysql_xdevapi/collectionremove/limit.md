<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionremove/limit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionRemove::limit

Limit number of documents to remove

# Description

    mysql_xdevapi\CollectionRemove mysql_xdevapi\CollectionRemove::limit(int $rows)

Sets the maximum number of documents to remove.

# Parameters

`rows`  
The maximum number of documents to remove.

# Return Values

Returns a CollectionRemove object that can be used to execute the command, or to add additional operations.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionRemove::limit` example

</div>

```
<?php

$res = $coll->remove('job in (\'Barista\', \'Programmatore\', \'Ballerino\', \'Programmatrice\')')->limit(5)->sort(['age desc', 'name asc'])->execute();

?>

   
```

</div>
