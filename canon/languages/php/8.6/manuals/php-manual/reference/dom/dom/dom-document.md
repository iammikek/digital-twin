<!-- Source: PHP Documentation, php/doc-en, reference/dom/dom/dom-document.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# 

<div data-wrapper="1" role="class">

This is the modern, spec-compliant equivalent of `DOMDocument`. It is the base class for `Dom\XMLDocument` and `Dom\HTMLDocument`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

abstract

</div>

<div data-wrapper="1" role="class">

Dom\Document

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

Dom\Implementation

</div>

<div data-wrapper="1" role="class">

implementation

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

URL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

documentURI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

characterSet

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

charset

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

inputEncoding

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\DocumentType

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

doctype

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

documentElement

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

Dom\HTMLCollection

</div>

<div data-wrapper="1" role="class">

children

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

Dom\HTMLElement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

body

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

Dom\HTMLElement

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

head

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

title

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Not documented yet

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

<div role="class" data-wrapper="1" role="comment">

Not documented yet

</div>

# Properties

<div data-wrapper="1" role="class">

  

  

`URL`  
Equivalent to `documentURI`.

`characterSet`  
The encoding of the document used for serialization. Upon parsing a document, this is set to the input encoding of that document.

`inputEncoding`  
Legacy alias for `characterSet`.

`charset`  
Legacy alias for `characterSet`.

  

`documentElement`  
The `Dom\Element` that is the document element. This evaluates to `null` for document without elements.

  

  

  

  

`body`  
The first child of the `html` element that is either a `body` tag or a `frameset` tag. These need to be in the HTML namespace. If no element matches, this evaluates to `null`.

`head`  
The first `head` element that is a child of the `html` element. These need to be in the HTML namespace. If no element matches, this evaluates to `null`.

`title`  
The title of the document as set by the `title` element for HTML or the SVG `title` element for SVG. If there is no title, this evaluates to the empty string.

</div>
