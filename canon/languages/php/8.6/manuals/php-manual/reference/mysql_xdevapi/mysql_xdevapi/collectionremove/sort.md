<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionremove/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionRemove::sort

Set the sorting criteria

# Description

    mysql_xdevapi\CollectionRemove mysql_xdevapi\CollectionRemove::sort(string $sort_expr)

Sort the result set by the field selected in the sort_expr argument. The allowed orders are ASC (Ascending) or DESC (Descending). This operation is equivalent to the 'ORDER BY' SQL operation and it follows the same set of rules.

# Parameters

`sort_expr`  
One or more sorting expressions can be provided. The evaluation is from left to right, and each expression is separated by a comma.

# Return Values

A CollectionRemove object that can be used to execute the command, or to add additional operations.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionRemove::sort` example

</div>

```
<?php

$res = $coll->remove('true')->sort('age desc')->limit(2)->execute();

?>

   
```

</div>
