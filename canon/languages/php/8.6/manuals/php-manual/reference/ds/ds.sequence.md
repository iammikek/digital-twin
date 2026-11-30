<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.sequence.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A Sequence describes the behaviour of values arranged in a single, linear dimension. Some languages refer to this as a "List". It’s similar to an array that uses incremental integer keys, with the exception of a few characteristics: Values will always be indexed as \[0, 1, 2, …, size - 1\]., Only allowed to access values by index in the range \[0, size - 1\].

</div>

<div data-wrapper="1" role="class">

Use cases: Wherever you would use an array as a list (not concerned with keys)., A more efficient alternative to `SplDoublyLinkedList` and `SplFixedArray`.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

Ds\Sequence

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Ds\Collection

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Changelog

| Version       | Description                              |
|---------------|------------------------------------------|
| PECL ds 1.3.0 | The interface now extends `ArrayAccess`. |
