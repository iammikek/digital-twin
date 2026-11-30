<!-- Source: PHP Documentation, php/doc-en, reference/io/streampollhandle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

An `Io\Poll\Handle` that allows a stream to be watched by an `Io\Poll\Context`.

</div>

<div data-wrapper="1" role="class">

Only streams that are backed by a file descriptor of the operating system can be polled, such as sockets and pipes. Which kinds of streams are accepted depends on the backend: for example, `Io\Poll\Backend::WSAPoll` only accepts sockets, and `Io\Poll\Backend::Epoll` rejects regular files.

</div>

<div data-wrapper="1" role="class">

Objects of this class cannot be cloned or serialized.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

StreamPollHandle

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Io\Poll\Handle

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
