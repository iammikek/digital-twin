<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/timeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::timeout

Get current socket I/O activity timeout value

# Description

    int GearmanClient::timeout()

Returns the timeout in milliseconds to wait for I/O activity.

# Parameters

# Return Values

Timeout in milliseconds to wait for I/O activity. A negative value means an infinite timeout.

# See Also

GearmanClient::setTimeout
