<!-- Source: PHP Documentation, php/doc-en, reference/trader/functions/trader-sarext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

trader_sarext

Parabolic SAR - Extended

# Description

    array trader_sarext(array $high, array $low, [float $startValue], [float $offsetOnReverse], [float $accelerationInitLong], [float $accelerationLong], [float $accelerationMaxLong], [float $accelerationInitShort], [float $accelerationShort], [float $accelerationMaxShort])

# Parameters

`high`  

`low`  

`startValue`  
Start value and direction. 0 for Auto, \>0 for Long, \<0 for Short. Valid range from [TRADER_REAL_MIN](#constant.trader-real-min) to [TRADER_REAL_MAX](#constant.trader-real-max).

`offsetOnReverse`  
Percent offset added/removed to initial stop on short/long reversal. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

`accelerationInitLong`  
Acceleration Factor initial value for the Long direction. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

`accelerationLong`  
Acceleration Factor for the Long direction. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

`accelerationMaxLong`  
Acceleration Factor maximum value for the Long direction. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

`accelerationInitShort`  
Acceleration Factor initial value for the Short direction. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

`accelerationShort`  
Acceleration Factor for the Short direction. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

`accelerationMaxShort`  
Acceleration Factor maximum value for the Short direction. Valid range from 0 to [TRADER_REAL_MAX](#constant.trader-real-max).

# Return Values

Returns an array with calculated data or false on failure.
