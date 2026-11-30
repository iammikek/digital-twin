<!-- Source: PHP Documentation, php/doc-en, reference/hrtime/hrtime-stopwatch/getlastelapsedtime.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

HRTime\StopWatch::getLastElapsedTime

Get elapsed time for the last interval

# Description

    float HRTime\StopWatch::getLastElapsedTime([int $unit])

Get elapsed time for the previously closed interval.

# Parameters

`unit`  
Time unit represented by a HRTime\Unit constant. Default is HRTime\Unit::SECOND.

# Return Values

Returns `float` indicating elapsed time.
