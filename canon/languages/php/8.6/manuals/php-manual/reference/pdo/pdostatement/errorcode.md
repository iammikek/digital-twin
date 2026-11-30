<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement/errorcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOStatement::errorCode

Fetch the SQLSTATE associated with the last operation on the statement handle

# Description

    string PDOStatement::errorCode()

# Parameters

# Return Values

Identical to PDO::errorCode, except that PDOStatement::errorCode only retrieves error codes for operations performed with PDOStatement objects.

# Examples

<div class="example">

<div class="title">

Retrieving an SQLSTATE code

</div>

```
<?php
/* Provoke an error -- the BONES table does not exist */
$err = $dbh->prepare('SELECT skull FROM bones');
$err->execute();

echo "\nPDOStatement::errorCode(): ";
print $err->errorCode();
?>

    
```

    PDOStatement::errorCode(): 42S02

        

</div>

# See Also

PDO::errorCode, PDO::errorInfo, PDOStatement::errorInfo
