<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel.events.input.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Events Input

<div data-wrapper="1" role="class">

An Input object is a container for data that the `parallel\Events` object will write to `parallel\Channel` objects as they become available. Multiple event loops may share an Input container - parallel does not verify the contents of the container when it is set as the input for a `parallel\Events` object.

</div>

> [!NOTE]
> When a `parallel\Events` object performs a write, the target is removed from the input object as if parallel\Events\Input::remove were called.

# Class synopsis

<div data-wrapper="1" role="class">

parallel\Events\Input

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

parallel\Events\Input

</div>
