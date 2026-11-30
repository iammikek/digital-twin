<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/decimal128.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

BSON type for the [Decimal128 floating-point format](https://en.wikipedia.org/wiki/Decimal128_floating-point_format), which supports numbers with up to 34 decimal digits (i.e. significant digits) and an exponent range of −6143 to +6144.

</div>

<div data-wrapper="1" role="class">

Unlike the double BSON type (i.e. `float` in PHP), which only stores an approximation of the decimal values, the decimal data type stores the exact value. For example, `MongoDB\BSON\Decimal128('9.99')` has a precise value of 9.99 where as a double 9.99 would have an approximate value of 9.9900000000000002131628….

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\Decimal128

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Decimal128

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Decimal128Interface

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
| PECL mongodb 1.3.0  | Implements MongoDB\BSON\Decimal128Interface.  |
| PECL mongodb 1.2.0  | Implements Serializable and JsonSerializable. |
