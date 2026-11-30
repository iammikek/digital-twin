<!-- Source: PHP Documentation, php/doc-en, reference/pdo_dblib/pdo-dblib.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A `PDO` subclass representing a connection using the DBLib PDO driver.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Pdo

</div>

<div data-wrapper="1" role="class">

Dblib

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

Pdo\Dblib::ATTR_CONNECTION_TIMEOUT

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

Pdo\Dblib::ATTR_QUERY_TIMEOUT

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

Pdo\Dblib::ATTR_STRINGIFY_UNIQUEIDENTIFIER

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

Pdo\Dblib::ATTR_VERSION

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

Pdo\Dblib::ATTR_TDS_VERSION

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

Pdo\Dblib::ATTR_SKIP_EMPTY_ROWSETS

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

Pdo\Dblib::ATTR_DATETIME_CONVERT

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Pdo\Dblib::ATTR_CONNECTION_TIMEOUT`  

`Pdo\Dblib::ATTR_QUERY_TIMEOUT`  

`Pdo\Dblib::ATTR_STRINGIFY_UNIQUEIDENTIFIER`  

`Pdo\Dblib::ATTR_VERSION`  

`Pdo\Dblib::ATTR_TDS_VERSION`  

`Pdo\Dblib::ATTR_SKIP_EMPTY_ROWSETS`  

`Pdo\Dblib::ATTR_DATETIME_CONVERT`  
This connection attribute controls the format of strings for datetime types. When this is `false`, PDO_DBLIB will return a datetime type as a string in the format that SQL Server returns it in (i.e. `"2017-10-27 10:22:44"`). When `true`, PDO_DBLIB will convert the datetime type into a string using a user-defined or locale format, as specified in the FreeTDS `locales.conf` file. By default, this attribute is `false`.

</div>
