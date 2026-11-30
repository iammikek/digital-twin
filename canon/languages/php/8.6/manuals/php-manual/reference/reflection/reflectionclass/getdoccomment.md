<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getdoccomment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getDocComment

Gets doc comments

# Description

    string ReflectionClass::getDocComment()

Gets doc comments from a class. Doc comments start with `/**`, followed by whitespace. If there are multiple doc comments above the class definition, the one closest to the class will be taken.

# Parameters

# Return Values

The doc comment if it exists, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionClass::getDocComment example

</div>

```
<?php
/**
 * A test class
 *
 * @param  foo bar
 * @return baz
 */
class TestClass { }

$rc = new ReflectionClass('TestClass');
var_dump($rc->getDocComment());
?>

    
```

    string(60) "/**
     * A test class
     *
     * @param  foo bar
     * @return baz
     */"

        

</div>

# See Also

ReflectionClass::getName
