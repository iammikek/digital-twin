<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The SplFileObject class offers an object-oriented interface for a file.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SplFileObject

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

SplFileInfo

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

RecursiveIterator

</div>

<div data-wrapper="1" role="class">

SeekableIterator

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

SplFileObject::DROP_NEW_LINE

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

SplFileObject::READ_AHEAD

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

SplFileObject::SKIP_EMPTY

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

SplFileObject::READ_CSV

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`SplFileObject::DROP_NEW_LINE`  
Drop newlines at the end of a line.

`SplFileObject::READ_AHEAD`  
Read on rewind/next.

`SplFileObject::SKIP_EMPTY`  
Skips empty lines in the file. This requires the `READ_AHEAD` flag be enabled, to work as expected.

`SplFileObject::READ_CSV`  
Read lines as CSV rows.

</div>

# Changelog

| Version | Description |
|---------|-------------|
