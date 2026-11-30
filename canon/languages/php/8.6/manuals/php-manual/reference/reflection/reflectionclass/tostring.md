<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::\_\_toString

Returns the string representation of the ReflectionClass object

# Description

    string ReflectionClass::__toString()

Returns the string representation of the ReflectionClass object.

# Parameters

# Return Values

A string representation of this `ReflectionClass` instance.

# Examples

<div class="example">

<div class="title">

ReflectionClass::\_\_toString example

</div>

```
<?php
$reflectionClass = new ReflectionClass('Exception');
echo $reflectionClass->__toString();
?>

    
```

    Class [ <internal:Core> class Exception ] {

      - Constants [0] {
      }

      - Static properties [0] {
      }

      - Static methods [0] {
      }

      - Properties [7] {
        Property [ <default> protected $message ]
        Property [ <default> private $string ]
        Property [ <default> protected $code ]
        Property [ <default> protected $file ]
        Property [ <default> protected $line ]
        Property [ <default> private $trace ]
        Property [ <default> private $previous ]
      }

      - Methods [10] {
        Method [ <internal:Core> final private method __clone ] {
        }

        Method [ <internal:Core, ctor> public method __construct ] {

          - Parameters [3] {
            Parameter #0 [ <optional> $message ]
            Parameter #1 [ <optional> $code ]
            Parameter #2 [ <optional> $previous ]
          }
        }

        Method [ <internal:Core> final public method getMessage ] {
        }

        Method [ <internal:Core> final public method getCode ] {
        }

        Method [ <internal:Core> final public method getFile ] {
        }

        Method [ <internal:Core> final public method getLine ] {
        }

        Method [ <internal:Core> final public method getTrace ] {
        }

        Method [ <internal:Core> final public method getPrevious ] {
        }

        Method [ <internal:Core> final public method getTraceAsString ] {
        }

        Method [ <internal:Core> public method __toString ] {
        }
      }
    }

        

</div>

# See Also

ReflectionClass::export, [\_\_toString()](#object.tostring)
