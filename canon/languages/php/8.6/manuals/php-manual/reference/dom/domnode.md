<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Class synopsis

<div data-wrapper="1" role="class">

DOMNode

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

DOMNode::DOCUMENT_POSITION_DISCONNECTED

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

DOMNode::DOCUMENT_POSITION_PRECEDING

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

DOMNode::DOCUMENT_POSITION_FOLLOWING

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

DOMNode::DOCUMENT_POSITION_CONTAINS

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

DOMNode::DOCUMENT_POSITION_CONTAINED_BY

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

DOMNode::DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC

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

string

</div>

<div data-wrapper="1" role="class">

nodeName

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

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

DOMNodeList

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

DOMNode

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

DOMNode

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

DOMNode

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

DOMNode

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

readonly

</div>

<div data-wrapper="1" role="class">

DOMNamedNodeMap

</div>

<div data-wrapper="1" role="class">

null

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

baseURI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

textContent

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`DOMNode::DOCUMENT_POSITION_DISCONNECTED`  
Set when the other node and reference node are not in the same tree.

`DOMNode::DOCUMENT_POSITION_PRECEDING`  
Set when the other node precedes the reference node.

`DOMNode::DOCUMENT_POSITION_FOLLOWING`  
Set when the other node follows the reference node.

`DOMNode::DOCUMENT_POSITION_CONTAINS`  
Set when the other node is an ancestor of the reference node.

`DOMNode::DOCUMENT_POSITION_CONTAINED_BY`  
Set when the other node is a descendant of the reference node.

`DOMNode::DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC`  
Set when the result depends on implementation-specific behaviour and may not be portable. This may happen with disconnected nodes or with attribute nodes.

</div>

# Properties

<div data-wrapper="1" role="class">

`nodeName`  
Returns the most accurate name for the current node type

`nodeValue`  
The value of this node, depending on its type. Contrary to the W3C specification, the node value of `DOMElement` nodes is equal to [DOMNode::textContent](#domnode.props.textcontent) instead of `null`.

`nodeType`  
Gets the type of the node. One of the predefined `XML_*_NODE` constants

`parentNode`  
The parent of this node. If there is no such node, this returns `null`.

`parentElement`  
The parent element of this element. If there is no such element, this returns `null`.

`childNodes`  
A `DOMNodeList` that contains all children of this node. If there are no children, this is an empty `DOMNodeList`.

`firstChild`  
The first child of this node. If there is no such node, this returns `null`.

`lastChild`  
The last child of this node. If there is no such node, this returns `null`.

`previousSibling`  
The node immediately preceding this node. If there is no such node, this returns `null`.

`nextSibling`  
The node immediately following this node. If there is no such node, this returns `null`.

`attributes`  
A `DOMNamedNodeMap` containing the attributes of this node (if it is a `DOMElement`) or `null` otherwise.

`isConnected`  
Whether the node is connected to a document

`ownerDocument`  
The `DOMDocument` object associated with this node, or `null` if this node does not have an associated document (e.g. if it is detached, or if it is a `DOMDocument`).

`namespaceURI`  
The namespace URI of this node, or `null` if it is unspecified.

`prefix`  
The namespace prefix of this node.

`localName`  
Returns the local part of the qualified name of this node.

`baseURI`  
The absolute base URI of this node or `null` if the implementation wasn't able to obtain an absolute URI.

`textContent`  
The text content of this node and its descendants.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Method DOMNode::compareDocumentPosition has been added. |
| 8.4.0 | Constants `DOMNode::DOCUMENT_POSITION_DISCONNECTED`, `DOMNode::DOCUMENT_POSITION_PRECEDING`, `DOMNode::DOCUMENT_POSITION_FOLLOWING`, `DOMNode::DOCUMENT_POSITION_CONTAINS`, `DOMNode::DOCUMENT_POSITION_CONTAINED_BY`, and `DOMNode::DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC` have been added. |
| 8.3.0 | Methods DOMNode::contains, and DOMNode::isEqualNode have been added. |
| 8.3.0 | Properties DOMNode::\$parentElement, and DOMNode::\$isConnected have been added. |
| 8.0.0 | The unimplemented methods DOMNode::compareDocumentPosition, DOMNode::isEqualNode, DOMNode::getFeature, DOMNode::setUserData and DOMNode::getUserData have been removed. |

# Notes

# See Also

<div data-wrapper="1" role="class">

[W3C specification of Node](https://www.w3.org/TR/2003/WD-DOM-Level-3-Core-20030226/DOM3-Core.html#core-ID-1950641247)

</div>
