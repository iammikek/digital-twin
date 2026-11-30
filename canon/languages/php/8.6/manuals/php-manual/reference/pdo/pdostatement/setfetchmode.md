<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement/setfetchmode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOStatement::setFetchMode

Set the default fetch mode for this statement

# Description

    true PDOStatement::setFetchMode(int $mode)

    true PDOStatement::setFetchMode(int $mode = PDO::FETCH_COLUMN, int $colno)

    true PDOStatement::setFetchMode(int $mode = PDO::FETCH_CLASS, string $class, array $constructorArgs = null)

    true PDOStatement::setFetchMode(int $mode = PDO::FETCH_INTO, object $object)

# Parameters

`mode`  
The fetch mode must be one of the [`PDO::FETCH_*`](#pdo.constants) constants.

`colno`  
Column number.

`class`  
Class name.

`constructorArgs`  
Constructor arguments. As of PHP 8.5.0, string keys act as named arguments. To pass a variable by reference, use a reference element: `$constructorArgs = [&$valByRef]`.

`object`  
Object.

# Return Values

# Errors/Exceptions

As of PHP 8.5.0, an Error is thrown if this method is called during a call to PDOStatement::fetch, PDOStatement::fetchObject, or PDOStatement::fetchAll.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The `constructorArgs` for `PDO::FETCH_CLASS` now follow CUFA (`call_user_func_array`) semantics: string keys act as named arguments, and automatic wrapping of by-value arguments for by-reference parameters has been removed. |
| 8.5.0 | Calling this method during a call to PDOStatement::fetch, PDOStatement::fetchObject, or PDOStatement::fetchAll now throws an Error. |

# Examples

<div class="example">

<div class="title">

Setting the fetch mode

</div>

The following example demonstrates how PDOStatement::setFetchMode changes the default fetch mode for a PDOStatement object.

```
<?php
$stmt = $dbh->query('SELECT name, colour, calories FROM fruit');
$stmt->setFetchMode(PDO::FETCH_NUM);
foreach ($stmt as $row) {
    print $row[0] . "\t" . $row[1] . "\t" . $row[2] . "\n";
}

    
```

    apple   red     150
    banana  yellow  250
    orange  orange  300
    kiwi    brown   75
    lemon   yellow  25
    pear    green   150

        

</div>
