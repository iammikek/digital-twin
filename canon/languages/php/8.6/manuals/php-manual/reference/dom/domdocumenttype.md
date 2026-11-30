<!-- Source: PHP Documentation, php/doc-en, reference/dom/domdocumenttype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Each `DOMDocument` has a `doctype` attribute whose value is either `null` or a `DOMDocumentType` object.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DOMDocumentType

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

DOMNamedNodeMap

</div>

<div data-wrapper="1" role="class">

entities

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

notations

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

publicId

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

systemId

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

internalSubset

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`publicId`  
The public identifier of the external subset.

`systemId`  
The system identifier of the external subset. This may be an absolute URI or not.

`name`  
The name of DTD; i.e., the name immediately following the `DOCTYPE` keyword.

`entities`  
A `DOMNamedNodeMap` containing the general entities, both external and internal, declared in the DTD.

`notations`  
A `DOMNamedNodeMap` containing the notations declared in the DTD.

`internalSubset`  
The internal subset as a string, or `null` if there is none. This does not contain the delimiting square brackets.

</div>
