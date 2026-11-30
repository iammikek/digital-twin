<!-- Source: PHP Documentation, php/doc-en, reference/pdo_pgsql/pdo/pgsql/copytofile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Pdo\Pgsql::copyToFile

Copy data from table into file

# Description

    bool Pdo\Pgsql::copyToFile(string $tableName, string $filename, [string $separator = "\t"], [string $nullAs = "\\\\N"], [string $fields = null])

Copies data from table into file specified by `filename` using `separator` as fields delimiter and `fields` list.

# Parameters

`filename`  
Filename to export data.

`fields`  
List of fields to export.

# Return Values

# Errors/Exceptions

If `filename` cannot be opened for writing, or cannot be written to, the failure is reported through the connection's error handling (see `PDO::ATTR_ERRMODE`); with `PDO::ERRMODE_EXCEPTION` a PDOException is thrown.

# Examples

<div id="pdo-pgsql.copytofile.example.basic" class="example">

<div class="title">

Pdo\Pgsql::copyToFile example

</div>

The table is written to `filename`, one record per line, with fields joined by `separator`.

```
<?php
$db = new Pdo\Pgsql('pgsql:dbname=test host=localhost', $user, $pass);
$db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$db->exec('CREATE TABLE fruits (id int, name text, qty int)');
$db->exec("INSERT INTO fruits VALUES (1, 'apple', 10), (2, 'banana', 20)");

$db->copyToFile('fruits', '/tmp/fruits.tsv');
echo file_get_contents('/tmp/fruits.tsv');
?>

   
```

    1   apple   10
    2   banana  20

       

</div>

# See Also

Pdo\Pgsql::copyFromFile

Pdo\Pgsql::copyFromArray

Pdo\Pgsql::copyToArray
