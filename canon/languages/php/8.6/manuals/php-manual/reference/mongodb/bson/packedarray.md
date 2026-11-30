<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a BSON array. This class is used when reading data as raw BSON and cannot be modified.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\PackedArray

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\PackedArray

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Type

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.17.0 | Implements MongoDB\BSON\Type. |
| PECL mongodb 1.17.0 | `MongoDB\BSON\PackedArray` cannot be serialized in contexts where a BSON document is expected. In earlier versions, the BSON array would have been converted to a document. |
