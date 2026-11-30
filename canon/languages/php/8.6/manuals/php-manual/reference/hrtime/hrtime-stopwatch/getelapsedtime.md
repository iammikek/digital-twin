<!-- Source: PHP Documentation, php/doc-en, reference/hrtime/hrtime-stopwatch/getelapsedtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

HRTime\StopWatch::getElapsedTime

Get elapsed time for all intervals

# Description

    float HRTime\StopWatch::getElapsedTime([int $unit])

Get elapsed time for all the previously closed intervals.

# Parameters

`unit`  
Time unit represented by a HRTime\Unit constant. Default is HRTime\Unit::SECOND.

# Return Values

Returns `float` indicating elapsed time.
