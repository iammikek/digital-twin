<!-- Source: PHP Documentation, php/doc-en, reference/pdo_odbc/pdo-odbc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A `PDO` subclass representing a connection using the ODBC PDO driver.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Pdo

</div>

<div data-wrapper="1" role="class">

Odbc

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

Pdo\Odbc::ATTR_USE_CURSOR_LIBRARY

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

Pdo\Odbc::ATTR_ASSUME_UTF8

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

Pdo\Odbc::SQL_USE_IF_NEEDED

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

Pdo\Odbc::SQL_USE_DRIVER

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

Pdo\Odbc::SQL_USE_ODBC

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Pdo\Odbc::ATTR_USE_CURSOR_LIBRARY`  
This option controls whether the ODBC cursor library is used. The ODBC cursor library supports some advanced ODBC features (e.g. block scrollable cursors), which may not be implemented by the driver. The following values are supported:

`Pdo\Odbc::SQL_USE_IF_NEEDED`  
Use the ODBC cursor library when needed. This is the default.

`Pdo\Odbc::SQL_USE_DRIVER`  
Never use the ODBC cursor library.

`Pdo\Odbc::SQL_USE_ODBC`  
Always use the ODBC cursor library.

`Pdo\Odbc::ATTR_ASSUME_UTF8`  
Windows only. If `true`, UTF-16 encoded character data (`CHAR`, `VARCHAR` and `LONGVARCHAR`) is converted to UTF-8 when reading from or writing data to the database. If `false` (the default), character encoding conversion may be done by the driver.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The fetch behaviour for larger columns has been changed. Rather than fetching 256 byte blocks, PDO_ODBC now tries to fetch a larger block size (the page size minus string overhead). Drivers returning `SQL_NO_TOTAL` in `SQLGetData` are also better handled. |
