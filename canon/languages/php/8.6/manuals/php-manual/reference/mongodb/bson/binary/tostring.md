<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/binary/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Binary::\_\_toString

Returns the Binary's data

# Description

    string MongoDB\BSON\Binary::__toString()

MongoDB\BSON\Binary::getData.

# Parameters

# Return Values

Returns the Binary's data.

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Binary::__toString` example

</div>

```
<?php

var_dump((string) new MongoDB\BSON\Binary('foo', MongoDB\BSON\Binary::TYPE_GENERIC));

?>

   
```

    string(3) "foo"

       

</div>

# See Also

MongoDB\BSON\Binary::getData

BSON Types
