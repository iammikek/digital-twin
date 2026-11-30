<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunction/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunction::\_\_toString

Returns the string representation of the ReflectionFunction object

# Description

    string ReflectionFunction::__toString()

Get a human-readable description of the function, its parameters and return values.

# Parameters

# Return Values

The string.

# Examples

<div class="example">

<div class="title">

ReflectionFunction::\_\_toString example

</div>

```
<?php
function title($title, $name)
{
    return sprintf("%s. %s\r\n", $title, $name);
}

echo new ReflectionFunction('title');
?>

    
```

    Function [ <user> function title ] {
      @@ Command line code 1 - 1

      - Parameters [2] {
        Parameter #0 [ <required> $title ]
        Parameter #1 [ <required> $name ]
      }
    }

        

</div>

# See Also

ReflectionFunction::export, [\_\_toString()](#object.tostring)
