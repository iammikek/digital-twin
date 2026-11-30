<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/javascript/getscope.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Javascript::getScope

Returns the Javascript's scope document

# Description

    object MongoDB\BSON\Javascript::getScope()

# Parameters

# Return Values

Returns the Javascript's scope document, or `null` if the is no scope.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Javascript::getScope` example

</div>

```
<?php

$js = new MongoDB\BSON\Javascript('function foo(bar) { return bar; }');
var_dump($js->getScope());

$js = new MongoDB\BSON\Javascript('function foo() { return foo; }', ['foo' => 42]);
var_dump($js->getScope());

?>

   
```

    NULL
    object(stdClass)#1 (1) {
      ["foo"]=>
      int(42)
    }

       

</div>

# See Also

BSON Types
