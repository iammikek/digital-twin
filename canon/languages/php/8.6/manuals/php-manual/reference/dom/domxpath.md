<!-- Source: PHP Documentation, php/doc-en, reference/dom/domxpath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Allows to use XPath 1.0 queries on HTML or XML documents.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

DOMXPath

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

DOMDocument

</div>

<div data-wrapper="1" role="class">

document

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

registerNodeNamespaces

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`document`  
The document that is linked to this object.

`registerNodeNamespaces`  
When set to `true`, namespaces in the node are registered.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | It is no longer possible to clone a `DOMXPath` object. Doing so will result in an exception being thrown. Prior to PHP 8.4.0 this resulted in an unusable object. |
| 8.0.0 | The `registerNodeNamespaces` property has been added. |
