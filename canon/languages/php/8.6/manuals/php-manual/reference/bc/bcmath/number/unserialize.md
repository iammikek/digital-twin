<!-- Source: PHP Documentation, php/doc-en, reference/bc/bcmath/number/unserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

BcMath\Number::\_\_unserialize

Deserializes a data parameter into a BcMath\Number object

# Description

    void BcMath\Number::__unserialize(array $data)

Deserializes a data parameter into a `BcMath\Number` object.

# Parameters

`data`  
The serialized data parameter as an associative `array`

# Errors/Exceptions

This method throws a ValueError if invalid serialized data is passed.

# See Also

BcMath\Number::\_\_construct

BcMath\Number::serialize
