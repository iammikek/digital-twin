<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/dom-dtdnamednodemap.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a named node map for entities and notation nodes of the DTD. It is similar to `Dom\NamedNodeMap`, but restricted to `Dom\Entity` and `Dom\Notation` nodes.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Dom\DtdNamedNodeMap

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

<div role="class" data-wrapper="1" role="comment">

Not documented yet

</div>

# Properties

<div data-wrapper="1" role="class">

`length`  
The total number of entities and notation nodes.

</div>

# Changelog

| Version | Description                                       |
|---------|---------------------------------------------------|
| 8.5.0   | Cloning a `Dom\DtdNamedNodeMap` object now fails. |
