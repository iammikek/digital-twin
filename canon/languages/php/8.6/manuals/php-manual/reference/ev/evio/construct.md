<!-- Source: PHP Documentation, php/doc-en, reference/ev/evio/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvIo::\_\_construct

Constructs EvIo watcher object

# Description

public

EvIo::\_\_construct

mixed

fd

int

events

callable

callback

mixed

data

int

priority

Constructs EvIo watcher object and starts the watcher automatically.

# Parameters

`fd`  
Can be a stream opened with `fopen` or similar functions, numeric file descriptor, or socket.

`events`  
`Ev::READ` and/or `Ev::WRITE`. See [the bit masks](#ev.constants.watcher-revents).

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# See Also

EvIo::createStopped

EvLoop::io
