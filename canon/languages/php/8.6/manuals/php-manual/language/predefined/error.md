<!-- Source: PHP Documentation, php/doc-en, language/predefined/error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Error` is the base class for errors that indicate programming mistakes. Such errors generally require a correction to the program rather than being handled during normal operation.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Error

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Throwable

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

message

</div>

<div data-wrapper="1" role="class">

""

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

""

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

code

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

file

</div>

<div data-wrapper="1" role="class">

""

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

line

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

trace

</div>

<div data-wrapper="1" role="class">

\[\]

</div>

<div data-wrapper="1" role="class">

private

</div>

<div data-wrapper="1" role="class">

Throwable

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

previous

</div>

<div data-wrapper="1" role="class">

null

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`message`  
The error message

`code`  
The error code

`file`  
The filename where the error happened

`line`  
The line where the error happened

`previous`  
The previously thrown exception

`string`  
The string representation of the stack trace

`trace`  
The stack trace as an array

</div>
