<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqdevice/run.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQDevice::run

Run the new device

# Description

    void ZMQDevice::run()

Runs the device.

# Parameters

# Return Values

Call to this method will block until the device is running. It is not recommended that devices are used from interactive scripts. On failure this method will throw ZMQDeviceException.
