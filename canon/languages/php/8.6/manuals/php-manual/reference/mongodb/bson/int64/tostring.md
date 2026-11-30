<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/int64/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Int64::\_\_toString

Returns the string representation of this Int64

# Description

    string MongoDB\BSON\Int64::__toString()

# Parameters

# Return Values

Returns the string representation of this Int64.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Int64::__toString` example

</div>

```
<?php

$int64 = new MongoDB\BSON\Int64('9223372036854775807');

var_dump((string) $int64);

?>

   
```

    string(19) "9223372036854775807"

       

</div>

# See Also

BSON Types
