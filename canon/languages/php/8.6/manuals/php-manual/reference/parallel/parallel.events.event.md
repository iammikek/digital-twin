<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel.events.event.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Event Objects

<div data-wrapper="1" role="class">

When an Event is returned, `Event::$object` shall be removed from the loop that returned it, should the event be a write event the `Input` for `Event::$source` shall also be removed.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

parallel\Events\Event

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

parallel\Events\Event

</div>

<div role="class" data-wrapper="1" role="comment">

Shall be one of

</div>

<div role="class" data-wrapper="1" role="comment">

Event\Type

</div>

<div role="class" data-wrapper="1" role="comment">

constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

type

</div>

<div role="class" data-wrapper="1" role="comment">

Shall be the source of the event (target name)

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

source

</div>

<div role="class" data-wrapper="1" role="comment">

Shall be either Future or Channel

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

object

</div>

<div data-wrapper="1" role="class">

object

</div>

<div role="class" data-wrapper="1" role="comment">

Shall be set for Read/Error events

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

value

</div>
