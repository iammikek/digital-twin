<!-- Source: PHP Documentation, php/doc-en, reference/dom/domcharacterdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents nodes with character data. No nodes directly correspond to this class, but other nodes do inherit from it.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DOMCharacterData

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

string

</div>

<div data-wrapper="1" role="class">

data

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

`data`  
The contents of the node.

`length`  
The length of the contents.

`nextElementSibling`  
The next sibling element or `null`.

`previousElementSibling`  
The previous sibling element or `null`.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | The `nextElementSibling` and `previousElementSibling` properties have been added. |
| 8.0.0 | `DOMCharacterData` implements DOMChildNode now. |

# See Also

<div data-wrapper="1" role="class">

[W3C specification of CharacterData](https://www.w3.org/TR/2003/WD-DOM-Level-3-Core-20030226/DOM3-Core.html#core-ID-FF21A306)

</div>
