<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.collection.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Collection` is the base interface which covers functionality common to all the data structures in this library. It guarantees that all structures are traversable, countable, and can be converted to json using `json_encode`.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

Ds\Collection

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

</div>

<div data-wrapper="1" role="class">

JsonSerializable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Changelog

| Version | Description |
|----|----|
| PECL ds 1.4.0 | `Collection` implements IteratorAggregate now instead of just Traversable. (This change came to the polyfill in 1.4.1.) |
