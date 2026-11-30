<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

When the start method of a Thread is invoked, the run method code will be executed in separate Thread, in parallel.

</div>

<div data-wrapper="1" role="class">

After the run method is executed the Thread will exit immediately, it will be joined with the creating Thread at the appropriate time.

</div>

> [!WARNING]
> Relying on the engine to determine when a Thread should join may cause undesirable behaviour; the programmer should be explicit, where possible.

# Class synopsis

<div data-wrapper="1" role="class">

Thread

</div>

<div data-wrapper="1" role="class">

Thread

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Threaded

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div data-wrapper="1" role="class">

Traversable

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>
