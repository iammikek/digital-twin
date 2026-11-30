<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/regex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

BSON type for a regular expression pattern and optional [flags](https://www.mongodb.com/docs/manual/reference/operator/query/regex/#op._S_options).

</div>

> [!NOTE]
> This BSON type is mainly used when querying the database. Alternatively, the [\$regex](https://www.mongodb.com/docs/manual/reference/operator/query/regex) query operator may be used.

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\Regex

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Regex

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\RegexInterface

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
| PECL mongodb 1.3.0  | Implements MongoDB\BSON\RegexInterface.       |
| PECL mongodb 1.2.0  | Implements Serializable and JsonSerializable. |
