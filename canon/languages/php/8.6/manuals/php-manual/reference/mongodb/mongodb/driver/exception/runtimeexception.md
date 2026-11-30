<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/exception/runtimeexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Thrown when the driver encounters a runtime error (e.g. internal error from [libmongoc](https://github.com/mongodb/mongo-c-driver)).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\RuntimeException

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\RuntimeException

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

RuntimeException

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

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

errorLabels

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

`errorLabels`  
Contains an array of error labels to go with an exception. For example, error labels can be used to detect whether a transaction can be retried safely if the `TransientTransactionError` label is present. The existence of a specific error label should be tested for with the MongoDB\Driver\Exception\RuntimeException::hasErrorLabel, instead of interpreting this `errorLabels` property manually.

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.6.0 | The MongoDB\Driver\Exception\RuntimeException::hasErrorLabel method and [MongoDB\Driver\Exception\RuntimeException::errorLabels](#mongodb-driver-exception-runtimeexception.props.errorlabels) property have been added. |
