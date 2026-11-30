<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/nowupdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::nowUpdate

Establishes the current time by querying the kernel, updating the time returned by Ev::now in the progress

# Description

    void Ev::nowUpdate()

Establishes the current time by querying the kernel, updating the time returned by Ev::now in the progress. This is a costly operation and is usually done automatically within Ev::run.

This method is rarely useful, but when some event callback runs for a very long time without entering the event loop, updating *libev* 's consideration of the current time is a good idea.

# Parameters

# Return Values

# See Also

Ev::now
