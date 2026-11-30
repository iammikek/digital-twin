<!-- Source: PHP Documentation, php/doc-en, reference/io/io.poll.handle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents something an `Io\Poll\Context` can watch. The interface has no methods and only identifies the objects accepted by Io\Poll\Context::add.

</div>

<div data-wrapper="1" role="class">

It cannot be implemented by userland classes; attempting to do so is a fatal error. `StreamPollHandle` is the implementation for streams.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

Io\Poll

</div>

<div data-wrapper="1" role="class">

Handle

</div>
