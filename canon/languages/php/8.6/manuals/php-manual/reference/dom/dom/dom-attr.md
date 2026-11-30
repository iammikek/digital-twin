<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/dom-attr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Dom\Attr` represents an attribute in the `Dom\Element` object.

</div>

<div data-wrapper="1" role="class">

This is the modern, spec-compliant equivalent of `DOMAttr`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Dom\Attr

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Dom\Node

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

name

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

value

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

ownerElement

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

specified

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
The namespace URI of the attribute.

`prefix`  
The namespace prefix of the attribute.

`localName`  
The local name of the attribute.

`name`  
The qualified name of the attribute.

`value`  
The value of the attribute.

> [!NOTE]
> Unlike the equivalent property in `DOMAttr`, this does not substitute entities.

`ownerElement`  
The element that contains the attribute or `null`.

`specified`  
Legacy option, always is `true`.

</div>

# See Also

<div data-wrapper="1" role="class">

WHATWG specification of Attr

</div>
