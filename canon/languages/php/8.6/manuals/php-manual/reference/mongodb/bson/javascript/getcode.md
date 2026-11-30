<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/javascript/getcode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Javascript::getCode

Returns the Javascript's code

# Description

    string MongoDB\BSON\Javascript::getCode()

# Parameters

# Return Values

Returns the Javascript's code.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Javascript::getCode` example

</div>

```
<?php

$js = new MongoDB\BSON\Javascript('function foo(bar) { return bar; }');
var_dump($js->getCode());

?>

   
```

    string(33) "function foo(bar) { return bar; }"

       

</div>

# See Also

BSON Types
