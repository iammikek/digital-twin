<!-- Source: PHP Documentation, php/doc-en, reference/ev/evprepare/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvPrepare::\_\_construct

Constructs EvPrepare watcher object

# Description

public

EvPrepare::\_\_construct

string

callback

string

data

string

priority

Constructs EvPrepare watcher object. And starts the watcher automatically. If a stopped watcher is needed, consider using EvPrepare::createStopped

# Parameters

`callback`  
See [Watcher callbacks](#ev.watcher-callbacks).

`data`  
Custom data associated with the watcher.

`priority`  
[Watcher priority](#ev.constants.watcher-pri)

# See Also

EvCheck
