<!-- Source: PHP Documentation, php/doc-en, reference/trader/functions/trader-sar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

trader_sar

Parabolic SAR

# Description

    array trader_sar(array $high, array $low, [float $acceleration], [float $maximum])

# Parameters

`high`  

`low`  

`acceleration`  
Acceleration Factor used up to the Maximum value. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

`maximum`  
Acceleration Factor Maximum value. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

# Return Values

Returns an array with calculated data or false on failure.
