<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/cursorid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `MongoDB\Driver\CursorID` class is a value object that represents a cursor ID. Instances of this class are returned by `MongoDB\Driver\Cursor::getId`.

</div>

> [!WARNING]
> This class has been *DEPRECATED* as of extension version 1.20.0 and was removed in 2.0. Applications have to update their usage of MongoDB\Driver\Cursor::getId to return `MongoDB\BSON\Int64` instead.

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\CursorId

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\CursorId

</div>

<div data-wrapper="1" role="class">

Serializable

</div>

<div data-wrapper="1" role="class">

Stringable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.20.0 | This class has been deprecated and will be removed in version 2.0. |
| PECL mongodb 1.12.0 | Implements Stringable for PHP 8.0+. |
| PECL mongodb 1.7.0 | Implements Serializable. |
