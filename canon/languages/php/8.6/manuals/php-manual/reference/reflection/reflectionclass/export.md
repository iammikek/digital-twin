<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/export.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::export

Exports a class

# Description

    string ReflectionClass::export(mixed $argument, [bool $return = false])

Exports a reflected class.

# Parameters

`argument`  

`return`  

# Return Values

# Examples

<div class="example">

<div class="title">

Basic usage of ReflectionClass::export

</div>

```
<?php
class Apple {
    public $var1;
    public $var2 = 'Orange';

    public function type() {
        return 'Apple';
    }
}
ReflectionClass::export('Apple');
?>

    
```

    Class [ <user> class Apple ] {
      @@ php shell code 1-8

      - Constants [0] {
      }

      - Static properties [0] {
      }

      - Static methods [0] {
      }

      - Properties [2] {
        Property [ <default> public $var1 ]
        Property [ <default> public $var2 ]
      }

      - Methods [1] {
        Method [ <user> public method type ] {
          @@ php shell code 5 - 7
        }
      }
    }

        

</div>

# See Also

ReflectionClass::getName, ReflectionClass::\_\_toString
