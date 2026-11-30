<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/exception/executiontimeoutexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Thrown when a query or command fails to complete within a specified time limit (e.g. [maxTimeMS](https://www.mongodb.com/docs/manual/tutorial/terminate-running-operations/#maxtimems)).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\ExecutionTimeoutException

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\ExecutionTimeoutException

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

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.5.0 | This class now extends `MongoDB\Driver\Exception\ServerException` instead of `MongoDB\Driver\Exception\RuntimeException`. |
