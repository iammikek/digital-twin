<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdoexception/getcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOException::getCode

Gets the SQLSTATE error code

# Description

    int PDOException::getCode()

Returns the exception code. This is the inherited Exception::getCode, but unlike in most other exceptions, the code is usually a `string`.

# Parameters

# Return Values

Returns the `SQLSTATE` as a five-character `string` (for example `"42S02"` or `"HY000"`), see PDO::errorCode.

If the connection fails in PDO::\_\_construct, returns the driver-specific error code as an `int` instead (for example `1045` for access denied in MySQL).

> [!CAUTION]
> The `code` parameter of Exception::\_\_construct only accepts an `int`, so passing this value to it when rethrowing the error as a different exception throws a TypeError. Casting it to `int` loses information (`"HY000"` becomes `0`). Pass the original exception as the `previous` parameter instead.

# Examples

<div class="example">

<div class="title">

PDOException::getCode example

</div>

```
<?php
$pdo = new PDO('sqlite::memory:');

try {
    $pdo->query('SELECT * FROM missing_table');
} catch (PDOException $e) {
    var_dump($e->getCode());
}
?>

   
```

    string(5) "HY000"

       

</div>

<div class="example">

<div class="title">

Rethrowing a PDOException

</div>

```
<?php
class DatabaseException extends RuntimeException {}

$pdo = new PDO('sqlite::memory:');

try {
    try {
        $pdo->query('SELECT * FROM missing_table');
    } catch (PDOException $e) {
        // Passing $e->getCode() as the code would throw a TypeError
        throw new DatabaseException('Query failed', previous: $e);
    }
} catch (DatabaseException $e) {
    echo $e->getMessage(), ': ', $e->getPrevious()->getCode(), "\n";
}
?>

   
```

    Query failed: HY000

       

</div>

# See Also

Exception::getCode

Exception::getPrevious

PDO::errorCode

PDOStatement::errorCode

PDO::errorInfo
