<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionmodify/unset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionModify::unset

Unset the value of document fields

# Description

    mysql_xdevapi\CollectionModify mysql_xdevapi\CollectionModify::unset(array $fields)

Removes attributes from documents in a collection.

# Parameters

`fields`  
The attributes to remove from documents in a collection.

# Return Values

CollectionModify object that can be used for further processing.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionModify::unset` example

</div>

```
<?php

$res = $coll->modify('job like :job_name')->unset(["age", "name"])->bind(['job_name' => 'Plumber'])->execute();

?>

   
```

</div>
