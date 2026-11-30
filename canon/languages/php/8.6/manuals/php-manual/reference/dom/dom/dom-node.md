<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/dom-node.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This is the modern, spec-compliant equivalent of `DOMNode`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Dom\Node

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Dom\Node::DOCUMENT_POSITION_DISCONNECTED

</div>

<div data-wrapper="1" role="class">

0x1

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Dom\Node::DOCUMENT_POSITION_PRECEDING

</div>

<div data-wrapper="1" role="class">

0x2

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Dom\Node::DOCUMENT_POSITION_FOLLOWING

</div>

<div data-wrapper="1" role="class">

0x4

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Dom\Node::DOCUMENT_POSITION_CONTAINS

</div>

<div data-wrapper="1" role="class">

0x8

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Dom\Node::DOCUMENT_POSITION_CONTAINED_BY

</div>

<div data-wrapper="1" role="class">

0x10

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

Dom\Node::DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC

</div>

<div data-wrapper="1" role="class">

0x20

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

nodeType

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

nodeName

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

baseURI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

isConnected

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Document

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

ownerDocument

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Node

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

parentNode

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

parentElement

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\NodeList

</div>

<div data-wrapper="1" role="class">

childNodes

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Node

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

firstChild

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Node

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

lastChild

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Node

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

previousSibling

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\Node

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

nextSibling

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

nodeValue

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

textContent

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Not documented yet

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

  

  

  

  

  

  

</div>

# Properties

<div data-wrapper="1" role="class">

  

`nodeName`  
Returns the most accurate name for the current node type.

- For elements, this is the HTML-uppercased qualified name.

- For attributes, this is the qualified name.

- For processing instructions, this is the target.

- For document type nodes, this is the name.

  

  

`ownerDocument`  
The `Dom\Document` object associated with this node, or `null` if this node is a document.

  

  

`childNodes`  
A `Dom\NodeList` that contains all children of this node. If there are no children, this is an empty `Dom\NodeList`.

  

  

  

  

`nodeValue`  
The value of this node, depending on its type.

  

</div>

# Notes

# See Also

<div data-wrapper="1" role="class">

WHATWG specification of Node

</div>
