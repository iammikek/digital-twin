<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/exception/bulkwriteexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Thrown when a bulk write operation fails.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\BulkWriteException

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\BulkWriteException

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

public

</div>

<div data-wrapper="1" role="class">

readonly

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
| PECL mongodb 2.3.0 | The `writeResult` property is now public readonly. |
| PECL mongodb 2.0.0 | This class now extends `MongoDB\Driver\Exception\ServerException` instead of `MongoDB\Driver\Exception\WriteException`. |
