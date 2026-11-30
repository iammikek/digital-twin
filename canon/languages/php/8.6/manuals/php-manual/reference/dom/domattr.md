<!-- Source: PHP Documentation, php/doc-en, reference/dom/domattr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`DOMAttr` represents an attribute in the `DOMElement` object.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DOMAttr

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

DOMNode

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

name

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

DOMElement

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

mixed

</div>

<div data-wrapper="1" role="class">

schemaTypeInfo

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

`name`  
The name of the attribute.

`ownerElement`  
The element which contains the attribute or `null`.

`schemaTypeInfo`  
Not implemented yet, always is `null`.

`specified`  
Not implemented yet, always is `true`.

`value`  
The value of the attribute.

> [!NOTE]
> Note, XML entities are expanded upon setting a value. Thus the `&` character has a special meaning. Setting `value` to itself will fail when `value` contains an `&`. To avoid entity expansion, use DOMElement::setAttribute instead.

</div>

# See Also

<div data-wrapper="1" role="class">

[W3C specification of Attr](https://www.w3.org/TR/2003/WD-DOM-Level-3-Core-20030226/DOM3-Core.html#core-ID-637646024)

</div>
