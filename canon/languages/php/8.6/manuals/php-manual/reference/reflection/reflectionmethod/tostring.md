<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::\_\_toString

Returns the string representation of the Reflection method object

# Description

    string ReflectionMethod::__toString()

Returns the string representation of the Reflection method object.

# Parameters

# Return Values

A string representation of this `ReflectionMethod` instance.

# Examples

<div class="example">

<div class="title">

ReflectionMethod::\_\_toString example

</div>

```
<?php
class HelloWorld {

    public function sayHelloTo($name) {
        return 'Hello ' . $name;
    }

}

$reflectionMethod = new ReflectionMethod(new HelloWorld(), 'sayHelloTo');
echo $reflectionMethod;
?>

    
```

    Method [ <user> public method sayHelloTo ] {
      @@ /var/www/examples/reflection.php 16 - 18

      - Parameters [1] {
        Parameter #0 [ <required> $name ]
      }
    }


        

</div>

# See Also

ReflectionMethod::export, [\_\_toString()](#object.tostring)
