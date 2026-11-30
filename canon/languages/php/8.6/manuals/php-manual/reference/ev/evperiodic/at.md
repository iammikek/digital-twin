<!-- Source: PHP Documentation, php/doc-en, reference/ev/evperiodic/at.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvPeriodic::at

Returns the absolute time that this watcher is supposed to trigger next

# Description

    float EvPeriodic::at()

When the watcher is active, returns the absolute time that this watcher is supposed to trigger next. This is not the same as the offset argument to EvPeriodic::set or EvPeriodic::\_\_construct, but indeed works even in interval mode.

# Parameters

# Return Values

Returns the absolute time this watcher is supposed to trigger next in seconds.
