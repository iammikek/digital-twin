<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`EventBuffer` represents Libevent's "evbuffer", an utility functionality for buffered I/O.

</div>

<div data-wrapper="1" role="class">

Event buffers are meant to be generally useful for doing the "buffer" part of buffered network I/O.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EventBuffer

</div>

<div data-wrapper="1" role="class">

EventBuffer

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventBuffer::EOL_ANY

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventBuffer::EOL_CRLF

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventBuffer::EOL_CRLF_STRICT

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventBuffer::EOL_LF

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventBuffer::PTR_SET

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventBuffer::PTR_ADD

</div>

<div data-wrapper="1" role="class">

1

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

int

</div>

<div data-wrapper="1" role="class">

length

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

contiguous_space

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`length`  
The number of bytes stored in an event buffer.

`contiguous_space`  
The number of bytes stored contiguously at the front of the buffer. The bytes in a buffer may be stored in multiple separate chunks of memory; the property returns the number of bytes currently stored in the first chunk.

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`EventBuffer::EOL_ANY`  
The end of line is any sequence of any number of carriage return and linefeed characters. This format is not very useful; it exists mainly for backward compatibility.

`EventBuffer::EOL_CRLF`  
The end of the line is an optional carriage return, followed by a linefeed. (In other words, it is either a `"\r\n"` or a `"\n"` .) This format is useful in parsing text-based Internet protocols, since the standards generally prescribe a `"\r\n"` line-terminator, but nonconformant clients sometimes say just `"\n"`.

`EventBuffer::EOL_CRLF_STRICT`  
The end of a line is a single carriage return, followed by a single linefeed. (This is also known as `"\r\n"`. The ASCII values are `0x0D` `0x0A` ).

`EventBuffer::EOL_LF`  
The end of a line is a single linefeed character. (This is also known as `"\n"`. It is ASCII value is `0x0A` .)

`EventBuffer::PTR_SET`  
Flag used as argument of EventBuffer::setPosition method. If this flag specified, the position pointer is moved to an absolute position within the buffer.

`EventBuffer::PTR_ADD`  
The same as `EventBuffer::PTR_SET`, except this flag causes EventBuffer::setPosition method to move position forward up to the specified number of bytes(instead of setting absolute position).

</div>
