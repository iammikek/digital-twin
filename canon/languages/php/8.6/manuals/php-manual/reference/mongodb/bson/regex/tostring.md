<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/regex/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Regex::\_\_toString

Returns the string representation of this Regex

# Description

    string MongoDB\BSON\Regex::__toString()

# Parameters

# Return Values

Returns the string representation of this Regex.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Regex::__toString` example

</div>

```
<?php

$regex = new MongoDB\BSON\Regex('regex', 'i');
var_dump((string) $regex);

?>

   
```

    string(8) "/regex/i"

       

</div>

# See Also

BSON Types
