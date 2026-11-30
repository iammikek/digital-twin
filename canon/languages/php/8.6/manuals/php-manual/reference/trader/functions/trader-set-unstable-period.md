<!-- Source: PHP Documentation, php/doc-en, reference/trader/functions/trader-set-unstable-period.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

trader_set_unstable_period

Set unstable period

# Description

    void trader_set_unstable_period(int $functionId, int $timePeriod)

Influences unstable period factor for functions, which are sensible to it. More information about unstable periods can be found on the [TA-Lib](https://ta-lib.org/api/?h=unstable#Unstable+Period) API documentation page.

# Parameters

`functionId`  
Function ID the factor should be set for. [TRADER_FUNC_UNST\_\*](#trader.constants) constant series can be used to affect the corresponding function.

`timePeriod`  
Unstable period value.

# Return Values
