<!-- Source: PHP Documentation, php/doc-en, reference/trader/functions/trader-ultosc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

trader_ultosc

Ultimate Oscillator

# Description

    array trader_ultosc(array $high, array $low, array $close, [int $timePeriod1], [int $timePeriod2], [int $timePeriod3])

# Parameters

`high`  

`low`  

`close`  

`timePeriod1`  
Number of bars for 1st period. Valid range from 1 to 100000.

`timePeriod2`  
Number of bars for 2nd period. Valid range from 1 to 100000.

`timePeriod3`  
Number of bars for 3rd period. Valid range from 1 to 100000.

# Return Values

Returns an array with calculated data or false on failure.
