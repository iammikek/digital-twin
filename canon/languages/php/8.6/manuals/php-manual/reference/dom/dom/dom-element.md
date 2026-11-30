<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/dom-element.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents an element.

</div>

<div data-wrapper="1" role="class">

This is the modern, spec-compliant equivalent of `DOMElement`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Dom\Element

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Dom\Node

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Dom\ParentNode

</div>

<div data-wrapper="1" role="class">

Dom\ChildNode

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited constants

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

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

namespaceURI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

prefix

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

localName

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

tagName

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

id

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

className

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\TokenList

</div>

<div data-wrapper="1" role="class">

classList

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\NamedNodeMap

</div>

<div data-wrapper="1" role="class">

attributes

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Element

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

firstElementChild

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Element

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

lastElementChild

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

childElementCount

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Element

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

previousElementSibling

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Element

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

nextElementSibling

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\HTMLCollection

</div>

<div data-wrapper="1" role="class">

children

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

innerHTML

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

outerHTML

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

substitutedNodeValue

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

<div role="class" data-wrapper="1" role="comment">

Not documented yet

</div>

# Properties

<div data-wrapper="1" role="class">

`namespaceURI`  
The namespace URI of the element.

`prefix`  
The namespace prefix of the element.

`localName`  
The local name of the element.

`tagName`  
The HTML-uppercased qualified name of the element.

  

`classList`  
Returns an instance of `Dom\TokenList` to easily manage the classes on this element.

`attributes`  
Returns an instance of `Dom\NamedNodeMap` that represents the attributes of this element.

  

  

  

  

  

  

  

`innerHTML`  
The inner HTML (or XML for XML documents) of the element.

`outerHTML`  
The outer HTML (or XML for XML documents) of the element, including the element itself. Available as of PHP 8.5.0.

`substitutedNodeValue`  
The node value with entity substitution enabled.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Added the Dom\Element::getElementsByClassName and Dom\Element::insertAdjacentHTML methods. |

# Notes
