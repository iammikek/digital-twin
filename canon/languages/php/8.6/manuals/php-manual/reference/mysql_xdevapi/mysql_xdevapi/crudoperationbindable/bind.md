<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/crudoperationbindable/bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CrudOperationBindable::bind

Bind value to placeholder

# Description

    mysql_xdevapi\CrudOperationBindable mysql_xdevapi\CrudOperationBindable::bind(array $placeholder_values)

Binds a value to a specific placeholder.

# Parameters

`placeholder_values`  
The name of the placeholders and the values to bind.

# Return Values

A CrudOperationBindable object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CrudOperationBindable::bind` example

</div>

```
<?php

$res = $coll->modify('name like :name')->arrayInsert('job[0]', 'Calciatore')->bind(['name' => 'ENTITY'])->execute();
$res = $table->delete()->orderby('age desc')->where('age < 20 and age > 12 and name != :name')->bind(['name' => 'Tierney'])->limit(2)->execute();

?>

   
```

</div>
