<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/pool.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A Pool is a container for, and controller of, an adjustable number of Workers.

</div>

<div data-wrapper="1" role="class">

Pooling provides a higher level abstraction of the Worker functionality, including the management of references in the way required by pthreads.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Pool

</div>

<div data-wrapper="1" role="class">

Pool

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

size

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

class

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

workers

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

ctor

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

last

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`size`  
maximum number of Workers this Pool can use

`class`  
the class of the Worker

`workers`  
references to Workers

`ctor`  
the arguments for constructor of new Workers

`last`  
offset in workers of the last Worker used

</div>
