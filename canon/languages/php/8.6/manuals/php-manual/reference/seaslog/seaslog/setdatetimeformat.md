<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/setdatetimeformat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::setDatetimeFormat

Set SeasLog datetime format style

# Description

    bool SeasLog::setDatetimeFormat(string $format)

Set SeasLog datetime format style.

# Parameters

`format`  
String. Such as \`Y-m-d H:i:s\` or \`Ymd His\`. See also first param \`format\` at `date`.

# Return Values

Return TRUE on setted datetime format success, FALSE on failure.

# Examples

<div class="example">

<div class="title">

`SeasLog::setDatetimeFormat` example

</div>

```
<?php

var_dump(SeasLog::setDateTimeFormat('Ymd His'));

?>

   
```

    bool(true)

       

</div>

# See Also

SeasLog::getDateTimeFormat
