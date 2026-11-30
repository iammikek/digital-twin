<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdorow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a row from a result set returned by PDOStatement::fetch called with `PDO::FETCH_LAZY` fetch mode.

</div>

<div data-wrapper="1" role="class">

Objects of this class cannot be instantiated and are not serializable.

</div>

<div data-wrapper="1" role="class">

The `PDORow` object allows access to the returned data as if both `PDO::FETCH_OBJ` and `PDO::FETCH_BOTH` mode were used. This means that the returned data can be accessed as object properties, and as an array both indexed by the column name and a column offset number.

</div>

> [!CAUTION]
> Accessing an undefined property returns `null` without emitting a warning.

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

PDORow

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

queryString

</div>

# Properties

<div data-wrapper="1" role="class">

`queryString`  
Query string used by the `PDOStatement` that returned the `PDORow` object.

</div>

# Errors/Exceptions

<div data-wrapper="1" role="class">

Throws an `Error` when trying to write to or `unset` any property.

</div>
