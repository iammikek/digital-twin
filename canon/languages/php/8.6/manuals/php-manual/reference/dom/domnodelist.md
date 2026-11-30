<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnodelist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a live list of nodes.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DOMNodeList

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

IteratorAggregate

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

length

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`length`  
The number of nodes in the list. The range of valid child node indices is 0 to `length - 1` inclusive.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Cloning a `DOMNodeList` object now fails. |
| 8.0.0 | `DOMNodeList` implements IteratorAggregate now. Previously, Traversable was implemented instead. |
| 7.2.0 | The `Countable` interface is implemented and returns the value of the [length](#domnodelist.props.length) property. |

# Notes

> [!NOTE]
> Nodes in the list can be accessed by array syntax.

# See Also

<div data-wrapper="1" role="class">

[W3C specification of NodeList](https://www.w3.org/TR/2003/WD-DOM-Level-3-Core-20030226/DOM3-Core.html#core-ID-536297177)

</div>
