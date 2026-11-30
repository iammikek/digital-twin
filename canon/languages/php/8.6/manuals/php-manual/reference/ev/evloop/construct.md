<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::\_\_construct

Constructs the event loop object

# Description

public

EvLoop::\_\_construct

int

flags

mixed

data

NULL

float

io_interval

0.0

float

timeout_interval

0.0

Constructs the event loop object.

# Parameters

`flags`  
One of the [event loop flags](#ev.constants.loop-flags)

`data`  
Custom data associated with the loop.

`io_interval`  
See [io_interval](#evloop.props.io-interval)

`timeout_interval`  
See [timeout_interval](#evloop.props.timeout-interval)

# See Also

EvLoop::defaultLoop
