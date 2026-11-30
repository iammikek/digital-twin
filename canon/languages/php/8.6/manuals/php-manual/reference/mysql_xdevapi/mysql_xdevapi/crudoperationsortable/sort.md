<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/crudoperationsortable/sort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CrudOperationSortable::sort

Sort results

# Description

    mysql_xdevapi\CrudOperationSortable mysql_xdevapi\CrudOperationSortable::sort(string $sort_expr)

Sort the result set by the field selected in the sort_expr argument. The allowed orders are ASC (Ascending) or DESC (Descending). This operation is equivalent to the 'ORDER BY' SQL operation and it follows the same set of rules.

# Parameters

`sort_expr`  
One or more sorting expressions can be provided. The evaluation is from left to right, and each expression is separated by a comma.

# Return Values

A CrudOperationSortable object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CrudOperationSortable::sort` example

</div>

```
<?php

$res = $coll->find('job like \'Cavia\'')->sort('age desc', '_id desc')->execute();

?>

   
```

</div>
