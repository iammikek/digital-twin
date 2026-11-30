<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-set-mock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_set_mock

Use mock instead of class for new objects

# Description

    void uopz_set_mock(string $class, mixed $mock)

If `mock` is a string containing the name of a class then it will be instantiated instead of `class`. `mock` can also be an object.

> [!NOTE]
> Only dynamic access to properties and methods will use the `mock` object. Static access still uses the original `class`. See [example](#uopz_set_mock.example.static) below.

# Parameters

`class`  
The name of the class to be mocked.

`mock`  
The mock to use in the form of a string containing the name of the class to use or an object. If a string is passed, it has to be the fully qualified class name. It is recommended to use the `::class` magic constant in this case.

# Return Values

# Changelog

| Version | Description |
|----|----|
| PECL uopz 6.0.0 | Mocking static members is no longer supported by this function. `uopz_redefine` and `uopz_set_return`, or [Componere](#book.componere) can be used instead. |

# Examples

<div class="example">

<div class="title">

`uopz_set_mock` example

</div>

```
<?php
class A {
    public function who() {
        echo "A";
    }
}

class mockA {
    public function who() {
        echo "mockA";
    }
}

uopz_set_mock(A::class, mockA::class);
(new A)->who();
?>

   
```

    mockA

       

</div>

<div class="example">

<div class="title">

`uopz_set_mock` example

</div>

```
<?php
class A {
    public function who() {
        echo "A";
    }
}

uopz_set_mock(A::class, new class {
                            public function who() {
                                echo "mockA";
                            }
                        });
(new A)->who();
?>

   
```

    mockA

       

</div>

<div id="uopz_set_mock.example.static" class="example">

<div class="title">

`uopz_set_mock` and static members

</div>

As of uopz 6.0.0 mocking static members is no longer supported.

```
<?php
class A {
    const CON = 'A';
    public static function who() {
        echo "A";
    }
}

uopz_set_mock(A::class, new class {
                            const CON = 'mockA';
                            public static function who() {
                                echo "mockA";
                            }
                        });
echo A::CON, PHP_EOL;
A::who();
?>

   
```

    A
    A

       

Output of the above example in uopz 5:

    mockA
    mockA

       

</div>

# See Also

uopz_get_mock

uopz_unset_mock
