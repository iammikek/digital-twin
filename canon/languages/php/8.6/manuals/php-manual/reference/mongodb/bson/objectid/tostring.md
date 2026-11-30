<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/objectid/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\ObjectId::\_\_toString

Returns the hexadecimal representation of this ObjectId

# Description

    string MongoDB\BSON\ObjectId::__toString()

# Parameters

# Return Values

Returns the hexadecimal representation of this ObjectId.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\ObjectId::__toString` example

</div>

```
<?php

var_dump((string) new MongoDB\BSON\ObjectId());
var_dump((string) new MongoDB\BSON\ObjectId('000000000000000000000001'));

?>

   
```

    string(24) "56731b49da14d8747d701211"
    string(24) "000000000000000000000001"

       

</div>

# See Also

ObjectId Reference

BSON Types: ObjectId
