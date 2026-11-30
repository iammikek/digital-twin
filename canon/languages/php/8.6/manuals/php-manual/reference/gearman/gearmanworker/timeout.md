<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/timeout.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::timeout

Get socket I/O activity timeout

# Description

    int GearmanWorker::timeout()

Returns the current time to wait, in milliseconds, for socket I/O activity.

# Parameters

# Return Values

A time period in milliseconds. A negative value indicates an infinite timeout.

# See Also

GearmanWorker::setTimeout
