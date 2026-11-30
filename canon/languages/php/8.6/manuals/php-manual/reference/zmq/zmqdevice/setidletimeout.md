<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqdevice/setidletimeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQDevice::setIdleTimeout

Set the idle timeout

# Description

    ZMQDevice ZMQDevice::setIdleTimeout(int $timeout)

Sets the idle callback timeout value. The idle callback is invoked periodically when the device is idle.

# Parameters

`timeout`  
The idle callback timeout value.

# Return Values

On success this method returns the current object.
