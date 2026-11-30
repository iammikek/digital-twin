<!-- Source: PHP Documentation, php/doc-en, reference/ev/evidle/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvIdle::\_\_construct

Constructs the EvIdle watcher object

# Description

public

EvIdle::\_\_construct

callable

callback

mixed

data

int

priority

Constructs the EvIdle watcher object and starts the watcher automatically.

# Parameters

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# See Also

EvIdle::createStopped

EvLoop::idle
