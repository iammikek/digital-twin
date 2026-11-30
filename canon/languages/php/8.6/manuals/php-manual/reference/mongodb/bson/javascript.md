<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/javascript.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

BSON type for Javascript code. An optional scope document may be specified that maps identifiers to values and defines the scope in which the code should be evaluated by the server.

</div>

> [!NOTE]
> This BSON type is mainly used when executing database commands that take a Javascript function as a parameter, such as [mapReduce](https://www.mongodb.com/docs/manual/reference/command/mapReduce/).

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\Javascript

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Javascript

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\JavascriptInterface

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Type

</div>

<div data-wrapper="1" role="class">

JsonSerializable

</div>

<div data-wrapper="1" role="class">

Stringable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version             | Description                                   |
|---------------------|-----------------------------------------------|
| PECL mongodb 1.12.0 | Implements Stringable for PHP 8.0+.           |
| PECL mongodb 1.3.0  | Implements MongoDB\BSON\JavascriptInterface.  |
| PECL mongodb 1.2.0  | Implements Serializable and JsonSerializable. |
