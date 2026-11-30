<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/functions/mysql-xdevapi.expression.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

expression

Bind prepared statement variables as parameters

# Description

    object mysql_xdevapi\expression(string $expression)

# Parameters

`expression`  

# Return Values

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Expression` example

</div>

```
<?php
$expression = mysql_xdevapi\Expression("[age,job]");

$res  = $coll->find("age > 30")->fields($expression)->limit(3)->execute();
$data = $res->fetchAll();

print_r($data);
?>

   
```

    <?php

       

</div>
