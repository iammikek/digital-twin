<!-- Source: PHP Documentation, php/doc-en, reference/pdo_firebird/pdo-firebird.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A `PDO` subclass representing a connection using the Firebird PDO driver.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Pdo

</div>

<div data-wrapper="1" role="class">

Firebird

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

PDO

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited constants

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::ATTR_DATE_FORMAT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::ATTR_TIME_FORMAT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::ATTR_TIMESTAMP_FORMAT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::TRANSACTION_ISOLATION_LEVEL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::READ_COMMITTED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::REPEATABLE_READ

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::SERIALIZABLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Pdo\Firebird::WRITABLE_TRANSACTION

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Pdo\Firebird::ATTR_DATE_FORMAT`  
Sets the date format.

`Pdo\Firebird::ATTR_TIME_FORMAT`  
Sets the time format.

`Pdo\Firebird::ATTR_TIMESTAMP_FORMAT`  
Sets the timestamp format.

`Pdo\Firebird::TRANSACTION_ISOLATION_LEVEL`  
Attribute to sets the transaction isolation level. This can be one of `Pdo\Firebird::READ_COMMITTED`, `Pdo\Firebird::REPEATABLE_READ`, or `Pdo\Firebird::SERIALIZABLE`.

`Pdo\Firebird::READ_COMMITTED`  
Flag denoting the ANSI transaction isolation level is read committed. This is the default behavior.

`Pdo\Firebird::REPEATABLE_READ`  
Flag denoting the ANSI transaction isolation level is repeatable read. This corresponds to Firebird's "snapshot" isolation level.

`Pdo\Firebird::SERIALIZABLE`  
Flag denoting the ANSI transaction isolation level is serializable. This corresponds to Firebird's "snapshot table stability" isolation level.

`Pdo\Firebird::WRITABLE_TRANSACTION`  
Boolean attribute used to toggle the transaction access mode between `READ ONLY` and `READ WRITE`. By default, it is `true` indicating `READ WRITE`.

</div>
