<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdo/rollback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::rollBack

Rolls back a transaction

# Description

    bool PDO::rollBack()

Rolls back the current transaction, as initiated by PDO::beginTransaction.

If the database was set to autocommit mode, this function will restore autocommit mode after it has rolled back the transaction.

Some databases, including MySQL, automatically issue an implicit COMMIT when a database definition language (DDL) statement such as DROP TABLE or CREATE TABLE is issued within a transaction. The implicit COMMIT will prevent you from rolling back any other changes within the transaction boundary.

# Parameters

# Return Values

# Errors/Exceptions

Throws a `PDOException` if there is no active transaction.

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

PDO::beginTransaction, PDO::commit, [Transactions and auto-commit](#pdo.transactions)
