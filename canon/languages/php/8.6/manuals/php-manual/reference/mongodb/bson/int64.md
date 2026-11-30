<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/int64.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

BSON type for a 64-bit integer. When decoding BSON to PHP data, this class is used when a 64-bit integer cannot be represented as a PHP integer on 32-bit platforms. These objects support overloaded [arithmetic](#language.operators.arithmetic), [bitwise](#language.operators.bitwise), and [comparison](#language.operators.comparison) operators.

</div>

<div data-wrapper="1" role="class">

When working with raw BSON data through the `MongoDB\BSON\Document`, `MongoDB\BSON\PackedArray`, and `MongoDB\BSON\Iterator` classes, any 64-bit integer will be returned as an instance of this class, regardless of platform and whether the value can be represented as a PHP integer. This ensures that values can be roundtripped without changing the type.

</div>

<div data-wrapper="1" role="class">

During BSON encoding, objects of this class will convert back to a 64-bit integer type, even when the value would fit in a 32-bit integer. This allows explicitly storing values as 64-bit integers in BSON.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\Int64

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Int64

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

| Version | Description |
|----|----|
| PECL mongodb 1.16.0 | The class can now be instantiated on all platforms. Added support for overloaded arithmetic, bitwise, and comparison operators. |
| PECL mongodb 1.12.0 | Implements Stringable for PHP 8.0+. |
