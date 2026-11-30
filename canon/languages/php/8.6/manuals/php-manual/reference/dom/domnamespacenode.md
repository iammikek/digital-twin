<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnamespacenode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Class synopsis

<div data-wrapper="1" role="class">

DOMNameSpaceNode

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

null

</div>

<div data-wrapper="1" role="class">

nodeValue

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

null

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

DOMDocument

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

DOMNode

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

DOMElement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

parentElement

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`nodeName`  
The qualified name of this node.

`nodeValue`  
The namespace URI declared by this node, or `null` if the empty namespace.

`nodeType`  
The type of the node. In this case it returns [ `XML_NAMESPACE_DECL_NODE` ](#dom.constants).

`prefix`  
The namespace prefix declared by this node.

`localName`  
The local part of the qualified name of this node.

`namespaceURI`  
The namespace URI declared by this node, or `null` if it is unspecified.

`isConnected`  
Whether the node is connected to a document.

`ownerDocument`  
The `DOMDocument` object associated with this node, or `null` if this node is a `DOMDocument`

`parentNode`  
The parent of this node. If there is no such node, this returns `null`.

`parentElement`  
The parent element of this node. If there is no such element, this returns `null`.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Properties DOMNameSpaceNode::\$parentElement, and DOMNameSpaceNode::\$isConnected have been added. |
