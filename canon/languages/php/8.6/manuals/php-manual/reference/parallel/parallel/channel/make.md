<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/channel/make.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Channel::make

Access

# Description

    Channel parallel\Channel::make(string $name)

Shall make an unbuffered channel with the given name

    Channel parallel\Channel::make(string $name, int $capacity)

Shall make a buffered channel with the given name and capacity

# Parameters

`name`  
The name of the channel.

`capacity`  
May be `Channel::Infinite` or a positive integer

# Exceptions

> [!WARNING]
> Shall throw `parallel\Channel\Error\Existence` if channel already exists.
