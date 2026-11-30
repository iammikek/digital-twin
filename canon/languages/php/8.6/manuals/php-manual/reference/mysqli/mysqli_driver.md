<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_driver.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `mysqli_driver` class is an instance of the monostate pattern, i.e. there is only one driver which can be accessed through an arbitrary amount of `mysqli_driver` instances.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

mysqli_driver

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

client_info

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

client_version

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

driver_version

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

report_mode

</div>

# Properties

<div data-wrapper="1" role="class">

`client_info`  
The Client API header version

`client_version`  
The Client version

`driver_version`  
The MySQLi Driver version

> [!WARNING]
> This property has been *deprecated* as of PHP 8.1.0. Relying on this property is highly discouraged.

`embedded`  
Whether MySQLi Embedded support is enabled

> [!WARNING]
> This property has been *removed* as of PHP 8.0.0.

`reconnect`  
Allow or prevent reconnect (see the [mysqli.reconnect](#ini.mysqli.reconnect) INI directive)

> [!WARNING]
> This property has been *removed* along with the [mysqli.reconnect](#ini.mysqli.reconnect) INI directive as of PHP 8.2.0.

`report_mode`  
Set to `MYSQLI_REPORT_OFF`, `MYSQLI_REPORT_ALL` or any combination of `MYSQLI_REPORT_STRICT` (throw Exceptions for errors), `MYSQLI_REPORT_ERROR` (report errors) and `MYSQLI_REPORT_INDEX` (errors regarding indexes). See also `mysqli_report`.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.2.0 | mysqli_driver::\$reconnect was removed. |
| 8.1.0 | mysqli_driver::\$driver_version has been deprecated. |
| 8.0.0 | mysqli_driver::\$embedded was removed. |
| 7.4.0 | mysqli_driver::embedded_server_start and mysqli_driver:embedded_server_end were removed. |
