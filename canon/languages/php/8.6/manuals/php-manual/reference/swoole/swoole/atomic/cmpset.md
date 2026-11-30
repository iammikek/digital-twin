<!-- Source: PHP Documentation, php/doc-en, reference/swoole/swoole/atomic/cmpset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Swoole\Atomic::cmpset

Compare and set the value of the atomic object.

# Description

    int Swoole\Atomic::cmpset(int $cmp_value, int $new_value)

# Parameters

`cmp_value`  
The value to compare with the current value of the atomic object.

`new_value`  
The value to set to the atomic object if the cmp_value is the same as the current value of the atomic object.

# Return Values

The new value of the atomic object.
