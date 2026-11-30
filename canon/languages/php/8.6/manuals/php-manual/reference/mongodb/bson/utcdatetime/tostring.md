<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/utcdatetime/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\UTCDateTime::\_\_toString

Returns the string representation of this UTCDateTime

# Description

    string MongoDB\BSON\UTCDateTime::__toString()

# Parameters

# Return Values

Returns the string representation of this UTCDateTime.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\UTCDateTime::__toString` example

</div>

```
<?php

$utcdatetime = new MongoDB\BSON\UTCDateTime(1416445411987);
var_dump((string) $utcdatetime);

?>

   
```

    string(13) "1416445411987"

       

</div>

# See Also

BSON Types: Date
