<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement/errorinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOStatement::errorInfo

Fetch extended error information associated with the last operation on the statement handle

# Description

    array PDOStatement::errorInfo()

# Parameters

# Return Values

PDOStatement::errorInfo returns an array of error information about the last operation performed by this statement handle. The array consists of at least the following fields:

| Element | Information |
|----|----|
| 0 | SQLSTATE error code (a five-character alphanumeric identifier defined in the ANSI SQL standard). |
| 1 | Driver specific error code. |
| 2 | Driver specific error message. |

# Examples

<div class="example">

<div class="title">

Displaying errorInfo() fields for a PDO_ODBC connection to a DB2 database

</div>

```
<?php
/* Provoke an error -- the BONES table does not exist */
$sth = $dbh->prepare('SELECT skull FROM bones');
$sth->execute();

echo "\nPDOStatement::errorInfo():\n";
$arr = $sth->errorInfo();
print_r($arr);
?>

    
```

    PDOStatement::errorInfo():
    Array
    (
        [0] => 42S02
        [1] => -204
        [2] => [IBM][CLI Driver][DB2/LINUX] SQL0204N  "DANIELS.BONES" is an undefined name.  SQLSTATE=42704
    )

        

</div>

# See Also

PDO::errorCode, PDO::errorInfo, PDOStatement::errorCode
