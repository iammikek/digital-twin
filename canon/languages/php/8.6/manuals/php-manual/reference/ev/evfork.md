<!-- Source: PHP Documentation, php/doc-en, reference/ev/evfork.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Fork watchers are called when a `fork()` was detected (usually because whoever signalled *libev* about it by calling EvLoop::fork ). The invocation is done before the event loop blocks next and before `EvCheck` watchers are being called, and only in the child after the fork. Note, that if whoever calling EvLoop::fork calls it in the wrong process, the fork handlers will be invoked, too.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EvFork

</div>

<div data-wrapper="1" role="class">

EvFork

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

EvWatcher

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>
