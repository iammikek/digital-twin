<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement/execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOStatement::execute

Executes a prepared statement

# Description

    bool PDOStatement::execute([array $params = null])

Execute the [prepared statement](#pdo.prepared-statements). If the prepared statement included parameter markers, either:

- PDOStatement::bindParam and/or PDOStatement::bindValue has to be called to bind either variables or values (respectively) to the parameter markers. Bound variables pass their value as input and receive the output value, if any, of their associated parameter markers

- or an array of input-only parameter values has to be passed

# Parameters

`params`  
An array of values with as many elements as there are bound parameters in the SQL statement being executed. All values are treated as `PDO::PARAM_STR`.

Multiple values cannot be bound to a single parameter; for example, it is not allowed to bind two values to a single named parameter in an IN() clause.

Binding more values than specified is not possible; if more keys exist in `params` than in the SQL specified in the PDO::prepare, then the statement will fail and an error is emitted.

# Return Values

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Execute a prepared statement with a bound variable and value

</div>

```
<?php
/* Execute a prepared statement by binding a variable and value */
$calories = 150;
$colour = 'gre';
$sth = $dbh->prepare('SELECT name, colour, calories
    FROM fruit
    WHERE calories < :calories AND colour LIKE :colour');
$sth->bindParam('calories', $calories, PDO::PARAM_INT);
/* Names can be prefixed with colons ":" too (optional) */
$sth->bindValue(':colour', "%$colour%");
$sth->execute();
?>

   
```

</div>

<div class="example">

<div class="title">

Execute a prepared statement with an array of named values

</div>

```
<?php
/* Execute a prepared statement by passing an array of insert values */
$calories = 150;
$colour = 'red';
$sth = $dbh->prepare('SELECT name, colour, calories
    FROM fruit
    WHERE calories < :calories AND colour = :colour');
$sth->execute(array('calories' => $calories, 'colour' => $colour));
/* Array keys can be prefixed with colons ":" too (optional) */
$sth->execute(array(':calories' => $calories, ':colour' => $colour));
?>

   
```

</div>

<div class="example">

<div class="title">

Execute a prepared statement with an array of positional values

</div>

```
<?php
/* Execute a prepared statement by passing an array of insert values */
$calories = 150;
$colour = 'red';
$sth = $dbh->prepare('SELECT name, colour, calories
    FROM fruit
    WHERE calories < ? AND colour = ?');
$sth->execute(array($calories, $colour));
?>

   
```

</div>

<div class="example">

<div class="title">

Execute a prepared statement with variables bound to positional placeholders

</div>

```
<?php
/* Execute a prepared statement by binding PHP variables */
$calories = 150;
$colour = 'red';
$sth = $dbh->prepare('SELECT name, colour, calories
    FROM fruit
    WHERE calories < ? AND colour = ?');
$sth->bindParam(1, $calories, PDO::PARAM_INT);
$sth->bindParam(2, $colour, PDO::PARAM_STR, 12);
$sth->execute();
?>

   
```

</div>

<div class="example">

<div class="title">

Execute a prepared statement using array for IN clause

</div>

```
<?php
/* Execute a prepared statement using an array of values for an IN clause */
$params = array(1, 21, 63, 171);
/* Create a string for the parameter placeholders filled to the number of params */
$place_holders = '?' . str_repeat(', ?', count($params) - 1);

/*
    This prepares the statement with enough unnamed placeholders for every value
    in our $params array. The values of the $params array are then bound to the
    placeholders in the prepared statement when the statement is executed.
    This is not the same thing as using PDOStatement::bindParam() since this
    requires a reference to the variable. PDOStatement::execute() only binds
    by value instead.
*/
$sth = $dbh->prepare("SELECT id, name FROM contacts WHERE id IN ($place_holders)");
$sth->execute($params);
?>

   
```

</div>

# Notes

> [!NOTE]
> Some drivers require the [cursor to be closed](#pdostatement.closecursor) before executing the next statement.

# See Also

PDO::prepare, PDOStatement::bindParam, PDOStatement::fetch, PDOStatement::fetchAll, PDOStatement::fetchColumn
