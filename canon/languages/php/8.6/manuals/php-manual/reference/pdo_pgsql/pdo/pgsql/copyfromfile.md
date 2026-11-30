<!-- Source: PHP Documentation, php/doc-en, reference/pdo_pgsql/pdo/pgsql/copyfromfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Pdo\Pgsql::copyFromFile

Copy data from file into table

# Description

    bool Pdo\Pgsql::copyFromFile(string $tableName, string $filename, [string $separator = "\t"], [string $nullAs = "\\\\N"], [string $fields = null])

Copies data from file specified by `filename` into table `tableName` using `separator` as fields delimiter and `fields` list

# Parameters

`filename`  
Filename containing the data to import.

# Return Values

# Errors/Exceptions

If `filename` cannot be opened for reading, the failure is reported through the connection's error handling (see `PDO::ATTR_ERRMODE`); with `PDO::ERRMODE_EXCEPTION` a PDOException is thrown.

# Examples

<div id="pdo-pgsql.copyfromfile.example.basic" class="example">

<div class="title">

Pdo\Pgsql::copyFromFile example

</div>

The file holds one record per line, with fields joined by `separator` (a tab by default).

```
<?php
$db = new Pdo\Pgsql('pgsql:dbname=test host=localhost', $user, $pass);
$db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$db->exec('CREATE TABLE fruits (id int, name text, qty int)');

file_put_contents('/tmp/fruits.tsv', "1\tapple\t10\n2\tbanana\t20\n");
$db->copyFromFile('fruits', '/tmp/fruits.tsv');

echo $db->query('SELECT count(*) FROM fruits')->fetchColumn(), "\n";
?>

   
```

    2

       

</div>

# See Also

Pdo\Pgsql::copyToFile

Pdo\Pgsql::copyFromArray

Pdo\Pgsql::copyToArray
