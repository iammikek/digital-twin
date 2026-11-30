<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdo/begintransaction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::beginTransaction

Initiates a transaction

# Description

    bool PDO::beginTransaction()

Turns off autocommit mode. While autocommit mode is turned off, changes made to the database via the PDO object instance are not committed until you end the transaction by calling PDO::commit. Calling PDO::rollBack will roll back all changes to the database and return the connection to autocommit mode.

Some databases, including MySQL, automatically issue an implicit COMMIT when a database definition language (DDL) statement such as DROP TABLE or CREATE TABLE is issued within a transaction. The implicit COMMIT will prevent you from rolling back any other changes within the transaction boundary.

# Parameters

# Return Values

# Errors/Exceptions

Throws a `PDOException` if there is already a transaction started or the driver does not support transactions.

# Examples

<div class="example">

<div class="title">

Roll back a transaction

</div>

The following example begins a transaction and issues two statements that modify the database before rolling back the changes. On MySQL, however, the DROP TABLE statement automatically commits the transaction so that none of the changes in the transaction are rolled back.

```
<?php
/* Begin a transaction, turning off autocommit */
$dbh->beginTransaction();

/* Change the database schema and data */
$sth = $dbh->exec("DROP TABLE fruit");
$sth = $dbh->exec("UPDATE dessert
    SET name = 'hamburger'");

/* Recognize mistake and roll back changes */
$dbh->rollBack();

/* Database connection is now back in autocommit mode */
?>

    
```

</div>

# See Also

PDO::commit, PDO::rollBack, [Transactions and auto-commit](#pdo.transactions)
