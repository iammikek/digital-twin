<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/exception/writeexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

> [!WARNING]
> This exception class is *DEPRECATED* as of extension version 1.20.0 and was removed in 2.0. This exception was never directly thrown by the extension. Applications should use `MongoDB\Driver\Exception\BulkWriteException` instead.

# Introduction

<div data-wrapper="1" role="class">

Base class for exceptions thrown by a failed write operation. The exception encapsulates a `MongoDB\Driver\WriteResult` object.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\WriteException

</div>

<div data-wrapper="1" role="class">

abstract

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\WriteException

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\ServerException

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\Exception

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\WriteResult

</div>

<div data-wrapper="1" role="class">

writeResult

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`writeResult`  
The `MongoDB\Driver\WriteResult` associated with the failed write operation.

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.20.0 | This class has been deprecated and will be removed in version 2.0. |
| PECL mongodb 1.5.0 | This class now extends `MongoDB\Driver\Exception\ServerException` instead of `MongoDB\Driver\Exception\RuntimeException`. |
