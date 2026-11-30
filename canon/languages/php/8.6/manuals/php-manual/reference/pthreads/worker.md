<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/worker.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Worker Threads have a persistent context, as such should be used over Threads in most cases.

</div>

<div data-wrapper="1" role="class">

When a Worker is started, the run method will be executed, but the Thread will not leave until one of the following conditions are met:

</div>

<div data-wrapper="1" role="class">

- the Worker goes out of scope (no more references remain)

- the programmer calls shutdown

- the script dies

</div>

<div data-wrapper="1" role="class">

This means the programmer can reuse the context throughout execution; placing objects on the stack of the Worker will cause the Worker to execute the stacked objects run method.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Worker

</div>

<div data-wrapper="1" role="class">

Worker

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Thread

</div>

<div data-wrapper="1" role="class">

Traversable

</div>

<div data-wrapper="1" role="class">

Countable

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
