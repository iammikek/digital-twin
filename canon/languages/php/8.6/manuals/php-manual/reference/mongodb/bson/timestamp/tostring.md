<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/timestamp/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Timestamp::\_\_toString

Returns the string representation of this Timestamp

# Description

    string MongoDB\BSON\Timestamp::__toString()

# Parameters

# Return Values

Returns the string representation of this Timestamp.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Timestamp::__toString` example

</div>

```
<?php

$timestamp = new MongoDB\BSON\Timestamp(1234, 5678);
var_dump((string) $timestamp);

?>

   
```

    string(11) "[1234:5678]"

       

</div>

# See Also

BSON Types: Timestamps
