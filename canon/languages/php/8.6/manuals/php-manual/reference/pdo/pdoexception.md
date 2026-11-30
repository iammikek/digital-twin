<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdoexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="exception">

Represents an error raised by PDO. You should not throw a `PDOException` from your own code.

</div>

<div data-wrapper="1" role="exception">

See also [???](#language.error-handling.throwable).

</div>

# Class synopsis

<div data-wrapper="1" role="exception">

PDOException

</div>

<div data-wrapper="1" role="exception">

extends

</div>

<div data-wrapper="1" role="exception">

RuntimeException

</div>

<div role="exception" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="exception">

protected

</div>

<div data-wrapper="1" role="exception">

int

</div>

<div data-wrapper="1" role="exception">

string

</div>

<div data-wrapper="1" role="exception">

code

</div>

<div data-wrapper="1" role="exception">

public

</div>

<div data-wrapper="1" role="exception">

array

</div>

<div data-wrapper="1" role="exception">

null

</div>

<div data-wrapper="1" role="exception">

errorInfo

</div>

<div data-wrapper="1" role="exception">

null

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="exception" data-wrapper="1" role="comment">

Methods

</div>

<div role="exception" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="exception">

`errorInfo`  
Corresponds to PDO::errorInfo or PDOStatement::errorInfo

`code`  
`SQLSTATE` error code. Use PDOException::getCode to access it.

</div>
