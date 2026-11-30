<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/utcdatetime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a [BSON date](https://www.mongodb.com/docs/manual/reference/bson-types/#date). The value is a 64-bit integer that represents the number of milliseconds since the Unix epoch (Jan 1, 1970). Negative values represent dates before 1970.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\UTCDateTime

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\UTCDateTime

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\UTCDateTimeInterface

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
| PECL mongodb 1.3.0  | Implements MongoDB\BSON\UTCDateTimeInterface. |
| PECL mongodb 1.2.0  | Implements Serializable and JsonSerializable. |
