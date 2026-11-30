<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/regex/getpattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Regex::getPattern

Returns the Regex's pattern

# Description

    string MongoDB\BSON\Regex::getPattern()

# Parameters

# Return Values

Returns the Regex's pattern.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Regex::getPattern` example

</div>

```
<?php

$regex = new MongoDB\BSON\Regex('regex', 'i');
var_dump($regex->getPattern());

?>

   
```

    string(5) "regex"

       

</div>

# See Also

BSON Types
