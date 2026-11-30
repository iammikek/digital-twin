<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel.events.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# The Event Loop

<div data-wrapper="1" role="class">

The Event loop monitors the state of sets of futures and or channels (targets) in order to perform read (parallel\Future::value, parallel\Channel::recv) and write (parallel\Channel::send) operations as the targets become available and the operations may be performed without blocking the event loop.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

parallel\Events

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

parallel\Events

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div data-wrapper="1" role="class">

Traversable

</div>

<div role="class" data-wrapper="1" role="comment">

Input

</div>

<div role="class" data-wrapper="1" role="comment">

Targets

</div>

<div role="class" data-wrapper="1" role="comment">

Behaviour

</div>

<div role="class" data-wrapper="1" role="comment">

Polling

</div>
