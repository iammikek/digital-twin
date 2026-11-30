<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/functions/runkit7-constant-add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

runkit7_constant_add

Similar to define(), but allows defining in class definitions as well

# Description

    bool runkit7_constant_add(string $constant_name, mixed $value, [int $newVisibility])

# Parameters

`constant_name`  
Name of constant to declare. Either a string to indicate a global constant, or `classname::constname` to indicate a class constant.

`value`  
NULL, Bool, Long, Double, String, Array, or Resource value to store in the new constant.

`newVisibility`  
Visibility of the constant, for class constants. Public by default. One of the `RUNKIT7_ACC_*` constants.

# Return Values

# See Also

define

runkit7_constant_redefine

runkit7_constant_remove
