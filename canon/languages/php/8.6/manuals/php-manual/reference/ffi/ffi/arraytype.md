<!-- Source: PHP Documentation, php/doc-en, reference/ffi/ffi/arraytype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FFI::arrayType

Dynamically constructs a new C array type

# Description

    FFI\CType FFI::arrayType(FFI\CType $type, array $dimensions)

Dynamically constructs a new C array type with elements of type defined by `type`, and dimensions specified by `dimensions`. In the following example `$t1` and `$t2` are equivalent array types:

<div class="informalexample">

```
<?php
$ffi = FFI::cdef();
$t1 = $ffi->type("int[2][3]");
$t2 = FFI::arrayType($ffi->type("int"), [2, 3]);
?>

    
```

</div>

# Parameters

`type`  
A valid C declaration as `string`, or an instance of `FFI\CType` which has already been created.

`dimensions`  
The dimensions of the type as `array`.

# Return Values

Returns the freshly created `FFI\CType` object.
