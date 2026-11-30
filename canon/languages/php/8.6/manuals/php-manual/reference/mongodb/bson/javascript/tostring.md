<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/javascript/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Javascript::\_\_toString

Returns the Javascript's code

# Description

    string MongoDB\BSON\Javascript::__toString()

MongoDB\BSON\Javascript::getCode.

# Parameters

# Return Values

Returns the Javascript's code.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Javascript::__toString` example

</div>

```
<?php

var_dump((string) new MongoDB\BSON\Javascript('function foo(bar) { return bar; }'));

?>

   
```

    string(33) "function foo(bar) { return bar; }"

       

</div>

# See Also

MongoDB\BSON\Javascript::getCode

BSON Types
