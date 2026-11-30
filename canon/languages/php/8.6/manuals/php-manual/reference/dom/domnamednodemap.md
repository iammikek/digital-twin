<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnamednodemap.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Class synopsis

<div data-wrapper="1" role="class">

DOMNamedNodeMap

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
The number of nodes in the map. The range of valid child node indices is `0` to `length - 1` inclusive.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Cloning a `DOMNamedNodeMap` object now fails. |
| 8.0.0 | The unimplemented methods DOMNamedNodeMap::setNamedItem, DOMNamedNodeMap::removeNamedItem, DOMNamedNodeMap::setNamedItemNS and DOMNamedNodeMap::removeNamedItem have been removed. |
| 8.0.0 | `DOMNamedNodeMap` implements IteratorAggregate now. Previously, Traversable was implemented instead. |

# Notes

> [!NOTE]
> Nodes in the map can be accessed by array syntax.
