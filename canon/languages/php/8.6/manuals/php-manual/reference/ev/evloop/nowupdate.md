<!-- Source: PHP Documentation, php/doc-en, reference/ev/evloop/nowupdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvLoop::nowUpdate

Establishes the current time by querying the kernel, updating the time returned by EvLoop::now in the progress

# Description

    void EvLoop::nowUpdate()

Establishes the current time by querying the kernel, updating the time returned by EvLoop::now in the progress. This is a costly operation and is usually done automatically within EvLoop::run.

# Parameters

# Return Values

# See Also

EvLoop::now

Ev::nowUpdate
