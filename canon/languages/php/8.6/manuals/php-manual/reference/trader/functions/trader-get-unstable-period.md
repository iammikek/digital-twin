<!-- Source: PHP Documentation, php/doc-en, reference/trader/functions/trader-get-unstable-period.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

trader_get_unstable_period

Get unstable period

# Description

    int trader_get_unstable_period(int $functionId)

Get unstable period factor for a particular function.

# Parameters

`functionId`  
Function ID the factor to be read for. [TRADER_FUNC_UNST\_\*](#trader.constants) series of constants should be used.

# Return Values

Returns the unstable period factor for the corresponding function.
