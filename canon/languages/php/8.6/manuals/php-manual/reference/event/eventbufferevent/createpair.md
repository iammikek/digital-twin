<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/createpair.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::createPair

Creates two buffer events connected to each other

# Description

    array EventBufferEvent::createPair(EventBase $base, [int $options = 0])

Returns array of two `EventBufferEvent` objects connected to each other. All the usual options are supported, except for `EventBufferEvent::OPT_CLOSE_ON_FREE`, which has no effect, and `EventBufferEvent::OPT_DEFER_CALLBACKS`, which is always on.

# Parameters

`base`  
Associated event base

`options`  
[EventBufferEvent::OPT\_\* constants](#) combined with bitwise `OR` operator.

# Return Values

Returns array of two `EventBufferEvent` objects connected to each other.

# Changelog

| Version          | Description         |
|------------------|---------------------|
| PECL event 1.9.0 | Method made static. |
