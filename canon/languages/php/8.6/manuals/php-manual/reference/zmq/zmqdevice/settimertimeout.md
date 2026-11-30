<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqdevice/settimertimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQDevice::setTimerTimeout

Set the timer timeout

# Description

    ZMQDevice ZMQDevice::setTimerTimeout(int $timeout)

Sets the timer callback timeout value. The timer callback is invoked periodically if it's set. Added in ZMQ extension version 1.1.0.

# Parameters

`timeout`  
The timer callback timeout value.

# Return Values

On success this method returns the current object.
