<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement/bindvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOStatement::bindValue

Binds a value to a parameter

# Description

    bool PDOStatement::bindValue(string $param, mixed $value, [int $type = PDO::PARAM_STR])

Binds a value to a corresponding named or question mark placeholder in the SQL statement that was used to prepare the statement.

# Parameters

`param`  
Parameter identifier. For a prepared statement using named placeholders, this will be a parameter name of the form `:name`. For a prepared statement using question mark placeholders, this will be the 1-indexed position of the parameter.

`value`  
The value to bind to the parameter.

`type`  
Explicit data type for the parameter using the [`PDO::PARAM_*` constants](#pdo.constants).

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Execute a prepared statement with named placeholders

</div>

```
<?php
/* Execute a prepared statement by binding PHP variables */
$calories = 150;
$colour = 'red';
$sth = $dbh->prepare('SELECT name, colour, calories
    FROM fruit
    WHERE calories < :calories AND colour = :colour');

/* Sets a parameter value using its name */
$sth->bindValue('calories', $calories, PDO::PARAM_INT);
/* Optionally, parameter names can also be prefixed with colons ":" */
$sth->bindValue(':colour', $colour, PDO::PARAM_STR);
$sth->execute();
?>

   
```

</div>

<div class="example">

<div class="title">

Execute a prepared statement with question mark placeholders

</div>

```
<?php
/* Execute a prepared statement by binding PHP variables */
$calories = 150;
$colour = 'red';
$sth = $dbh->prepare('SELECT name, colour, calories
    FROM fruit
    WHERE calories < ? AND colour = ?');
$sth->bindValue(1, $calories, PDO::PARAM_INT);
$sth->bindValue(2, $colour, PDO::PARAM_STR);
$sth->execute();
?>

   
```

</div>

# See Also

PDO::prepare, PDOStatement::execute, PDOStatement::bindParam
