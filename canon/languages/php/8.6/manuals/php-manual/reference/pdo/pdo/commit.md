<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdo/commit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::commit

Commits a transaction

# Description

    bool PDO::commit()

Commits a transaction, returning the database connection to autocommit mode until the next call to PDO::beginTransaction starts a new transaction.

# Parameters

# Return Values

# Errors/Exceptions

Throws a `PDOException` if there is no active transaction.

# Examples

<div class="example">

<div class="title">

Committing a basic transaction

</div>

```
<?php
/* Begin a transaction, turning off autocommit */
$dbh->beginTransaction();

/* Insert multiple records on an all-or-nothing basis */
$sql = 'INSERT INTO fruit
    (name, colour, calories)
    VALUES (?, ?, ?)';

$sth = $dbh->prepare($sql);

foreach ($fruits as $fruit) {
    $sth->execute(array(
        $fruit->name,
        $fruit->colour,
        $fruit->calories,
    ));
}

/* Commit the changes */
$dbh->commit();

/* Database connection is now back in autocommit mode */
?>

    
```

</div>

<div class="example">

<div class="title">

Committing a DDL transaction

</div>

```
<?php
/* Begin a transaction, turning off autocommit */
$dbh->beginTransaction();

/* Change the database schema */
$sth = $dbh->exec("DROP TABLE fruit");

/* Commit the changes */
$dbh->commit();

/* Database connection is now back in autocommit mode */
?>

    
```

</div>

> [!NOTE]
> Not all databases will allow transactions to operate on DDL statements: some will generate errors, whereas others (including MySQL) will automatically commit the transaction after the first DDL statement has been encountered.

# See Also

PDO::beginTransaction, PDO::rollBack, [Transactions and auto-commit](#pdo.transactions)
