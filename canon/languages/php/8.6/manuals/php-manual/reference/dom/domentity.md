<!-- Source: PHP Documentation, php/doc-en, reference/dom/domentity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This interface represents a known entity, either parsed or unparsed, in an XML document.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DOMEntity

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

null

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

null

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

notationName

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

actualEncoding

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

encoding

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

version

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
The public identifier associated with the entity if specified, and `null` otherwise.

`systemId`  
The system identifier associated with the entity if specified, and `null` otherwise. This may be an absolute URI or not.

`notationName`  
For unparsed entities, the name of the notation for the entity. For parsed entities, this is `null`.

`actualEncoding`  
*Deprecated as of PHP 8.4.0*. This has always been equal to `null`.

`encoding`  
*Deprecated as of PHP 8.4.0*. This has always been equal to `null`.

`version`  
*Deprecated as of PHP 8.4.0*. This has always been equal to `null`.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `actualEncoding`, `encoding`, and `version` are formally deprecated now because they have always been equal to `null`. |
