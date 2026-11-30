<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Allows you to implement your own protocol handlers and streams for use with all the other filesystem functions (such as `fopen`, `fread` etc.).

</div>

> [!NOTE]
> This is *NOT* a real class, only a prototype of how a class defining its own protocol should be.

> [!NOTE]
> Implementing the methods in other ways than described here can lead to undefined behaviour.

<div data-wrapper="1" role="class">

An instance of this class is initialized as soon as a stream function tries to access the protocol it is associated with.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

streamWrapper

</div>

<div data-wrapper="1" role="class">

streamWrapper

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

resource

</div>

<div data-wrapper="1" role="class">

context

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

resource `context`  
The current [context](#context), or `null` if no context was passed to the caller function.

Use the `stream_context_get_options` to parse the context.

> [!NOTE]
> This property *must* be public so PHP can populate it with the actual context resource.

</div>

# See Also

<div data-wrapper="1" role="class">

[???](#stream.streamwrapper.example-1), `stream_wrapper_register`, `stream_wrapper_unregister`, `stream_wrapper_restore`

</div>
