<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionfind/having.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionFind::having

Set condition for aggregate functions

# Description

    mysql_xdevapi\CollectionFind mysql_xdevapi\CollectionFind::having(string $sort_expr)

This function can be used after the 'field' operation in order to make a selection on the documents to extract.

# Parameters

`sort_expr`  
This must be a valid SQL expression, the use of aggreate functions is allowed

# Return Values

CollectionFind object that can be used for further processing

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionFind::having` example

</div>

```
<?php

//Assuming $coll is a valid Collection object

//Find all the documents for which the 'age' is greather than 40,
//Only the columns 'name' and 'age' are returned in the Result object
$res = $coll->find()->fields(['name','age'])->having('age > 40')->execute();

?>

   
```

</div>
