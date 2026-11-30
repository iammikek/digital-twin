<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/getdatetimeformat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::getDatetimeFormat

Get SeasLog datetime format style

# Description

    string SeasLog::getDatetimeFormat()

Get SeasLog datetime format style. Use the Function SeasLog::getDatetimeFormat will get the value of [seaslog.default_datetime_format](#ini.seaslog.default-datetime-format) what configured in php.ini(seaslog.ini).

# Parameters

# Return Values

Get SeasLog datetime format style of [seaslog.default_datetime_format](#ini.seaslog.default-datetime-format). Use the Function SeasLog::setDatetimeFormat will change this value.

# Examples

<div class="example">

<div class="title">

`SeasLog::getDatetimeFormat` example

</div>

```
<?php

var_dump(SeasLog::getDateTimeFormat());
var_dump(SeasLog::setDateTimeFormat('Ymd His'));
var_dump(SeasLog::getDateTimeFormat());

?>

   
```

    string(11) "Y-m-d H:i:s"
    bool(true)
    string(7) "Ymd His"

       

</div>

# See Also

SeasLog::setDatetimeFormat
