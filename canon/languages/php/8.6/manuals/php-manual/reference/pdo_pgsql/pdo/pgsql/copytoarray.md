<!-- Source: PHP Documentation, php/doc-en, reference/pdo_pgsql/pdo/pgsql/copytoarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Pdo\Pgsql::copyToArray

Copy data from database table into PHP array

# Description

    array Pdo\Pgsql::copyToArray(string $tableName, [string $separator = "\t"], [string $nullAs = "\\\\N"], [string $fields = null])

Copies data from `tableName` into array using `separator` as fields delimiter and `fields` list

# Parameters

`fields`  
List of fields to export.

# Return Values

Returns an array of rows,.

# Examples

<div id="pdo-pgsql.copytoarray.example.basic" class="example">

<div class="title">

Pdo\Pgsql::copyToArray example

</div>

Each returned element is one record, with fields joined by `separator` and a trailing newline.

```
<?php
$db = new Pdo\Pgsql('pgsql:dbname=test host=localhost', $user, $pass);
$db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$db->exec('CREATE TABLE fruits (id int, name text, qty int)');
$db->exec("INSERT INTO fruits VALUES (1, 'apple', 10), (2, 'banana', 20)");

$rows = $db->copyToArray('fruits');
var_export($rows);
?>

   
```

    array (
      0 => '1   apple   10
    ',
      1 => '2   banana  20
    ',
    )

       

</div>

# See Also

Pdo\Pgsql::copyFromArray

Pdo\Pgsql::copyFromFile

Pdo\Pgsql::copyToFile
