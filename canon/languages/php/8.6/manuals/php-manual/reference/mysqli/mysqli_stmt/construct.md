<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_stmt/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_stmt::\_\_construct

Constructs a new

mysqli_stmt

object

# Description

<div data-wrapper="1" role="mysqli_stmt">

public

</div>

<div data-wrapper="1" role="mysqli_stmt">

mysqli_stmt::\_\_construct

</div>

<div data-wrapper="1" role="mysqli_stmt">

mysqli

</div>

<div data-wrapper="1" role="mysqli_stmt">

mysql

</div>

<div data-wrapper="1" role="mysqli_stmt">

string

</div>

<div data-wrapper="1" role="mysqli_stmt">

null

</div>

<div data-wrapper="1" role="mysqli_stmt">

query

</div>

<div data-wrapper="1" role="mysqli_stmt">

null

</div>

This method constructs a new `mysqli_stmt` object.

# Parameters

`link`  
A valid `mysqli` object.

`query`  
The query, as a string. If this parameter is `null`, then the constructor behaves identically to `mysqli_stmt_init`, otherwise it behaves as per `mysqli_prepare`.

# Errors/Exceptions

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `query` is now nullable. |

# See Also

`mysqli_prepare`, `mysqli_stmt_init`
