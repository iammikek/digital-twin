<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-get-mock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_get_mock

Get the current mock for a class

# Description

    mixed uopz_get_mock(string $class)

Returns the current mock for `class`.

# Parameters

`class`  
The name of the mocked class.

# Return Values

Either a string containing the name of the mock, or an object, or `null` if no mock has been set.

# Examples

<div class="example">

<div class="title">

`uopz_get_mock` example

</div>

```
<?php
class A {
    public static function who() {
        echo "A";
    }
}

class mockA {
    public static function who() {
        echo "mockA";
    }
}

uopz_set_mock(A::class, mockA::class);
echo uopz_get_mock(A::class);
?>

   
```

    mockA

       

</div>

# See Also

uopz_set_mock

uopz_unset_mock
