<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

# Class synopsis

<div data-wrapper="1" role="class">

XSLTProcessor

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

doXInclude

</div>

<div data-wrapper="1" role="class">

false

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

cloneDocument

</div>

<div data-wrapper="1" role="class">

false

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

maxTemplateDepth

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

maxTemplateVars

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`doXInclude`  
Whether to perform xIncludes.

`cloneDocument`  
Whether to perform the transformation on a clone of the document.

`maxTemplateDepth`  
The maximum template recursion depth.

`maxTemplateVars`  
The maximum number of variables in the template.

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The properties `doXInclude` and `cloneDocument` are now explicitly defined on the class. |
| 8.4.0 | Added properties `maxTemplateDepth` and `maxTemplateVars`. |
