<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionmodify/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionModify::sort

Set the sorting criteria

# Description

    mysql_xdevapi\CollectionModify mysql_xdevapi\CollectionModify::sort(string $sort_expr)

Sorts the result set by the field selected in the sort_expr argument. The allowed orders are ASC (Ascending) or DESC (Descending). This operation is equivalent to the 'ORDER BY' SQL operation and it follows the same set of rules.

# Parameters

`sort_expr`  
One or more sort expressions can be provided. The evaluation is from left to right and each expression must be separated by a comma.

# Return Values

CollectionModify object that can be used for further processing.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionModify::sort` example

</div>

```
<?php

$res = $coll->modify('true')->sort('name desc', 'age asc')->limit(4)->set('Married', 'NO')->execute();

?>

   
```

</div>
