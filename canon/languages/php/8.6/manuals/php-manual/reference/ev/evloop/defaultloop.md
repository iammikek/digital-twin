<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/defaultloop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::defaultLoop

Returns or creates the default event loop

# Description

    EvLoop EvLoop::defaultLoop([int $flags = Ev::FLAG_AUTO], [mixed $data = NULL], [float $io_interval = 0.], [float $timeout_interval = 0.])

If the default event loop is not created, EvLoop::defaultLoop creates it with the specified parameters. Otherwise, it just returns the object representing previously created instance ignoring all the parameters.

# Parameters

`flags`  
One of the [event loop flags](#ev.constants.loop-flags)

`data`  
Custom data to associate with the loop.

`io_collect_interval`  
See [io_interval](#evloop.props.io-interval)

`timeout_collect_interval`  
See [timeout_interval](#evloop.props.timeout-interval)

# Return Values

Returns EvLoop object on success.

# See Also

EvLoop::\_\_construct
