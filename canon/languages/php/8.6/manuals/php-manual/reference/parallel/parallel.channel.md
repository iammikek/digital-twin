<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel.channel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Unbuffered Channels

<div data-wrapper="1" role="class">

An unbuffered channel will block on calls to parallel\Channel::send until there is a receiver, and block on calls to parallel\Channel::recv until there is a sender. This means an unbuffered channel is not only a way to share data among tasks but also a simple method of synchronization.

</div>

<div data-wrapper="1" role="class">

An unbuffered channel is the fastest way to share data among tasks, requiring the least copying.

</div>

# Buffered Channels

<div data-wrapper="1" role="class">

A buffered channel will not block on calls to parallel\Channel::send until capacity is reached, calls to parallel\Channel::recv will block until there is data in the buffer.

</div>

# Closures over Channels

<div data-wrapper="1" role="class">

A powerful feature of parallel channels is that they allow the exchange of closures between tasks (and runtimes).

</div>

<div data-wrapper="1" role="class">

When a closure is sent over a channel the closure is buffered, it doesn't change the buffering of the channel transmitting the closure, but it does effect the static scope inside the closure: The same closure sent to different runtimes, or the same runtime, will not share their static scope.

</div>

<div data-wrapper="1" role="class">

This means that whenever a closure is executed that was transmitted by a channel, static state will be as it was when the closure was buffered.

</div>

# Anonymous Channels

<div data-wrapper="1" role="class">

The anonymous channel constructor allows the programmer to avoid assigning names to every channel: parallel will generate a unique name for anonymous channels.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

parallel\Channel

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

parallel\Channel

</div>

<div role="class" data-wrapper="1" role="comment">

Anonymous Constructor

</div>

<div role="class" data-wrapper="1" role="comment">

Access

</div>

<div role="class" data-wrapper="1" role="comment">

Sharing

</div>

<div role="class" data-wrapper="1" role="comment">

Closing

</div>

<div role="class" data-wrapper="1" role="comment">

Constant for Infinitely Buffered

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

Infinite

</div>
