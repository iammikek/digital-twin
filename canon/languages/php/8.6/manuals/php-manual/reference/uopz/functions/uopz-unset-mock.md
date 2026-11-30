<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-unset-mock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_unset_mock

Unset previously set mock

# Description

    void uopz_unset_mock(string $class)

Unsets the previously set mock for `class`.

# Parameters

`class`  
The name of the mocked class.

# Return Values

# Errors/Exceptions

A `RuntimeException` is thrown, if no mock was previously set for `class`.

# Examples

<div class="example">

<div class="title">

`uopz_unset_mock` example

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
uopz_unset_mock(A::class);
A::who();
?>

   
```

    A

       

</div>

# See Also

uopz_set_mock

uopz_get_mock
