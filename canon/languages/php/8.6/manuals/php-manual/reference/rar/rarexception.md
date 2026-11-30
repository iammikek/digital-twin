<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class serves two purposes: it is the type of the exceptions thrown by the RAR extension functions and methods and it allows, through static methods to query and define the error behaviour of the extension, i.e., whether exceptions are thrown or only warnings are emitted.

</div>

<div data-wrapper="1" role="class">

The following error codes are used:

</div>

<div data-wrapper="1" role="class">

- -1 - error outside UnRAR library

- 11 - insufficient memory

- 12 - bad data

- 13 - bad archive

- 14 - unknown format

- 15 - file open error

- 16 - file create error

- 17 - file close error

- 18 - read error

- 19 - write error

- 20 - buffer too small

- 21 - unknown RAR error

- 22 - password required but not given

</div>

# Class synopsis

<div data-wrapper="1" role="class">

RarException

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

RarException

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Exception

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>
