<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/crudoperationskippable/skip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CrudOperationSkippable::skip

Number of operations to skip

# Description

    mysql_xdevapi\CrudOperationSkippable mysql_xdevapi\CrudOperationSkippable::skip(int $skip)

Skip this number of records in the returned operation.

# Parameters

`skip`  
Number of elements to skip.

# Return Values

A CrudOperationSkippable object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CrudOperationSkippable::skip` example

</div>

```
<?php

$res = $coll->find('job like \'Programmatore\'')->limit(1)->skip(3)->sort('age asc')->execute();

?>

   
```

</div>
