<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::\_\_construct

Constructs a ReflectionClass

# Description

<div data-wrapper="1" role="ReflectionClass">

public

</div>

<div data-wrapper="1" role="ReflectionClass">

ReflectionClass::\_\_construct

</div>

<div data-wrapper="1" role="ReflectionClass">

object

</div>

<div data-wrapper="1" role="ReflectionClass">

string

</div>

<div data-wrapper="1" role="ReflectionClass">

objectOrClass

</div>

Constructs a new `ReflectionClass` object.

# Parameters

`objectOrClass`  
Either a `string` containing the name of the class to reflect, or an `object`.

# Errors/Exceptions

Throws `ReflectionException` if the class to reflect does not exist.

# Examples

<div class="example">

<div class="title">

Basic usage ReflectionClass

</div>

```
<?php
$reflection = new ReflectionClass('Exception');
echo $reflection;
?>

    
```

    Class [ <internal:Core> class Exception implements Stringable, Throwable ] {

      - Constants [0] {
      }

      - Static properties [0] {
      }

      - Static methods [0] {
      }

      - Properties [7] {
        Property [ protected $message = '' ]
        Property [ private string $string = '' ]
        Property [ protected $code = 0 ]
        Property [ protected string $file = '' ]
        Property [ protected int $line = 0 ]
        Property [ private array $trace = [] ]
        Property [ private ?Throwable $previous = NULL ]
      }

      - Methods [11] {
        Method [ <internal:Core> private method __clone ] {

          - Parameters [0] {
          }
          - Return [ void ]
        }

        Method [ <internal:Core, ctor> public method __construct ] {

          - Parameters [3] {
            Parameter #0 [ <optional> string $message = "" ]
            Parameter #1 [ <optional> int $code = 0 ]
            Parameter #2 [ <optional> ?Throwable $previous = null ]
          }
        }

        Method [ <internal:Core> public method __wakeup ] {

          - Parameters [0] {
          }
          - Tentative return [ void ]
        }

        Method [ <internal:Core, prototype Throwable> final public method getMessage ] {

          - Parameters [0] {
          }
          - Return [ string ]
        }

        Method [ <internal:Core, prototype Throwable> final public method getCode ] {

          - Parameters [0] {
          }
        }

        Method [ <internal:Core, prototype Throwable> final public method getFile ] {

          - Parameters [0] {
          }
          - Return [ string ]
        }

        Method [ <internal:Core, prototype Throwable> final public method getLine ] {

          - Parameters [0] {
          }
          - Return [ int ]
        }

        Method [ <internal:Core, prototype Throwable> final public method getTrace ] {

          - Parameters [0] {
          }
          - Return [ array ]
        }

        Method [ <internal:Core, prototype Throwable> final public method getPrevious ] {

          - Parameters [0] {
          }
          - Return [ ?Throwable ]
        }

        Method [ <internal:Core, prototype Throwable> final public method getTraceAsString ] {

          - Parameters [0] {
          }
          - Return [ string ]
        }

        Method [ <internal:Core, prototype Stringable> public method __toString ] {

          - Parameters [0] {
          }
          - Return [ string ]
        }
      }
    }

        

</div>

# See Also

ReflectionObject::\_\_construct, [Constructors](#language.oop5.decon.constructor)
