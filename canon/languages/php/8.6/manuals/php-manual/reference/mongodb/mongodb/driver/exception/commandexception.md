<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/exception/commandexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Thrown when a command fails.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\CommandException

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\Exception\CommandException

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

object

</div>

<div data-wrapper="1" role="class">

resultDocument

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

`resultDocument`  
The result document associated with the failed command.

</div>

# Changelog

| Version            | Description                                           |
|--------------------|-------------------------------------------------------|
| PECL mongodb 2.3.0 | The `resultDocument` property is now public readonly. |
