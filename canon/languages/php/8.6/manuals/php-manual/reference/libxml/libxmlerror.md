<!-- Source: PHP Documentation, php/doc-en, reference/libxml/libxmlerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Contains various information about errors thrown by libxml. The error codes are described within the official [xmlError API documentation](https://gnome.pages.gitlab.gnome.org/libxml2/devhelp/libxml2-xmlerror.html).

</div>

# Class synopsis

<div data-wrapper="1" role="class">

LibXMLError

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

level

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

code

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

column

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

message

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

file

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

line

</div>

# Properties

<div data-wrapper="1" role="class">

`level`  
the severity of the error (one of the following constants: `LIBXML_ERR_WARNING`, `LIBXML_ERR_ERROR` or `LIBXML_ERR_FATAL`)

`code`  
The error's code.

`column`  
The column where the error occurred.

> [!NOTE]
> This property isn't entirely implemented in libxml and therefore `0` is often returned.

`message`  
The error message, if any.

`file`  
The filename, or empty if the XML was loaded from a string.

`line`  
The line where the error occurred.

</div>
