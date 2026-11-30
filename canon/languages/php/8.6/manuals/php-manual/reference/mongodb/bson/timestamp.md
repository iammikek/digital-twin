<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/timestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a [BSON timestamp](https://www.mongodb.com/docs/manual/reference/bson-types/#timestamps), The value consists of a 4-byte timestamp (i.e. seconds since the epoch) and a 4-byte increment.

</div>

> [!NOTE]
> This is an internal MongoDB type used for replication and sharding. It is not intended for general date storage (`MongoDB\BSON\UTCDateTime` should be used instead).

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\Timestamp

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Timestamp

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\TimestampInterface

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
| PECL mongodb 1.3.0  | Implements MongoDB\BSON\TimestampInterface.   |
| PECL mongodb 1.2.0  | Implements Serializable and JsonSerializable. |
