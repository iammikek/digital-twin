<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/crudoperationlimitable/limit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CrudOperationLimitable::limit

Set result limit

# Description

    mysql_xdevapi\CrudOperationLimitable mysql_xdevapi\CrudOperationLimitable::limit(int $rows)

Sets the maximum number of records or documents to return.

# Parameters

`rows`  
The maximum number of records or documents.

# Return Values

A CrudOperationLimitable object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CrudOperationLimitable::limit` example

</div>

```
<?php

$res = $coll->find()->fields(['name as n','age as a','job as j'])->groupBy('j')->limit(11)->execute();
$res = $table->update()->set('age',69)->where('age > 15 and age < 22')->limit(4)->orderby(['age asc','name desc'])->execute();

?>

   
```

</div>
