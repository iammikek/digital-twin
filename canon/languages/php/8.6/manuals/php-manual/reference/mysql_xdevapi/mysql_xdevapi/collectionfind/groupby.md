<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionfind/groupby.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionFind::groupBy

Set grouping criteria

# Description

    mysql_xdevapi\CollectionFind mysql_xdevapi\CollectionFind::groupBy(string $sort_expr)

This function can be used to group the result set by one or more columns. It is often used with aggregate functions such as `COUNT`, `MAX`, `MIN`, `SUM` etc.

# Parameters

`sort_expr`  
The column or columns that have to be used for the group operation, this can either be a single string or an array of string arguments, one for each column.

# Return Values

A CollectionFind object that can be used for further processing.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionFind::groupBy` example

</div>

```
<?php

// Assuming $coll is a valid Collection object

// Extract all the documents from the Collection and group the results by the 'name' field
$res = $coll->find()->groupBy('name')->execute();

?>

   
```

</div>
