<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionremove/bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionRemove::bind

Bind value to placeholder

# Description

    mysql_xdevapi\CollectionRemove mysql_xdevapi\CollectionRemove::bind(array $placeholder_values)

Bind a parameter to the placeholder in the search condition of the remove operation.

The placeholder has the form of :NAME where ':' is a common prefix that must always exists before any NAME where NAME is the name of the placeholder. The bind method accepts a list of placeholders if multiple entities have to be substituted in the search condition of the remove operation.

# Parameters

`placeholder_values`  
Placeholder values to substitute in the search condition. Multiple values are allowed and have to be passed as an array of mappings PLACEHOLDER_NAME-\>PLACEHOLDER_VALUE.

# Return Values

A CollectionRemove object that can be used to execute the command, or to add additional operations.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionRemove::bind` example

</div>

```
<?php

$res = $coll->remove('age > :age_from and age < :age_to')->bind(['age_from' => 20, 'age_to' => 50])->limit(7)->execute();

?>

   
```

</div>
