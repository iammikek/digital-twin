<!-- Source: PHP Documentation, php/doc-en, reference/simplexml/simplexmlelement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents an element in an XML document.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SimpleXMLElement

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Stringable

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div data-wrapper="1" role="class">

RecursiveIterator

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Get methods (such as SimpleXMLElement::asXML or SimpleXMLElement::getName) and casting a `SimpleXMLElement` to a `string` no longer implicitly rewind the iterator. The iterator must now be rewound explicitly, using SimpleXMLElement::rewind, where needed. |
| 8.0.0 | `SimpleXMLElement` implements Stringable, Countable, and RecursiveIterator now. |
