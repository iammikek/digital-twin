<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel/channel/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

parallel\Channel::\_\_construct

Channel Construction

# Description

    parallel\Channel::__construct()

Shall make an anonymous unbuffered channel

    parallel\Channel::__construct(int $capacity)

Shall make an anonymous buffered channel with the given capacity

# Parameters

`capacity`  
May be `Channel::Infinite` or a positive integer
