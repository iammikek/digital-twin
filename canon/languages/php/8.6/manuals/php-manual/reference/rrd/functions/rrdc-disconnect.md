<!-- Source: PHP Documentation, php/doc-en, reference/rrd/functions/rrdc-disconnect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rrdc_disconnect

Close any outstanding connection to rrd caching daemon

# Description

    void rrdc_disconnect()

Close any outstanding connection to rrd caching daemon.

This function is automatically called when the whole PHP process is terminated. It depends on used SAPI. For example, it's called automatically at the end of command line script.

It's up user whether he wants to call this function at the end of every request or otherwise.

# Parameters

# Return Values
