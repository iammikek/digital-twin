<!-- Source: PHP Documentation, php/doc-en, language/predefined/traversable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Interface to detect if a class is traversable using [`foreach`](#control-structures.foreach).

</div>

<div data-wrapper="1" role="class">

Abstract base interface that cannot be implemented alone. Instead, it must be implemented by either IteratorAggregate or Iterator.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

Traversable

</div>

<div data-wrapper="1" role="class">

This interface has no methods; its only purpose is to be the base interface for all traversable classes.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The Traversable interface can now be implemented by abstract classes. Extending classes must implement Iterator or IteratorAggregate. |

# Notes

> [!NOTE]
> Internal (built-in) classes that implement this interface can be used in a [`foreach`](#control-structures.foreach) construct and do not need to implement IteratorAggregate or Iterator.

> [!NOTE]
> Prior to PHP 8.0.0, this internal engine interface couldn't be directly implemented in PHP scripts — not even by abstract classes. Either IteratorAggregate or Iterator must be used instead.
