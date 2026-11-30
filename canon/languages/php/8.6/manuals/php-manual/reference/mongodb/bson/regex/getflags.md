<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/regex/getflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Regex::getFlags

Returns the Regex's flags

# Description

    string MongoDB\BSON\Regex::getFlags()

# Parameters

# Return Values

Returns the Regex's flags.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Regex::getFlags` example

</div>

```
<?php

$regex = new MongoDB\BSON\Regex('regex', 'i');
var_dump($regex->getFlags());

?>

   
```

    string(1) "i"

       

</div>

# See Also

BSON Types

Supported regular expression flags
