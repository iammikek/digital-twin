<!-- Source: PHP Documentation, php/doc-en, reference/dom/domelement.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Class synopsis

<div data-wrapper="1" role="class">

DOMElement

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

DOMNode

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

DOMParentNode

</div>

<div data-wrapper="1" role="class">

DOMChildNode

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

tagName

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

string

</div>

<div data-wrapper="1" role="class">

id

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

mixed

</div>

<div data-wrapper="1" role="class">

schemaTypeInfo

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

firstElementChild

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

DOMElement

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

DOMElement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

nextElementSibling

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

# Properties

<div data-wrapper="1" role="class">

`childElementCount`  
The number of child elements.

`firstElementChild`  
First child element or `null`.

`lastElementChild`  
Last child element or `null`.

`nextElementSibling`  
The next sibling element or `null`.

`previousElementSibling`  
The previous sibling element or `null`.

`schemaTypeInfo`  
Not implemented yet, always return `null`

`tagName`  
The element name

`className`  
A string representing the classes of the element separated by spaces.

`id`  
Reflects the element ID through the `"id"` attribute.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | The `className` and `id` properties and the DOMElement::getAttributeNames, DOMElement::insertAdjacentElement, DOMElement::insertAdjacentText, and DOMElement::toggleAttribute methods have been added. |
| 8.0.0 | The `firstElementChild`, `lastElementChild`, `childElementCount`, `previousElementSibling`, and `nextElementSibling` properties have been added. |
| 8.0.0 | `DOMElement` implements DOMParentNode and DOMChildNode now. |

# Notes
